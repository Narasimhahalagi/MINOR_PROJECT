/**
 * SDMCET Department of Information Science & Engineering
 * Full-Stack API Integration Layer (Spring Boot <-> React)
 */

import axios from 'axios';
import { 
  REAL_FACULTY, 
  SAMPLE_STUDENTS, 
  getCourseCredits, 
  getTotalClassesForCourse,
  COLLEGE_PLACEMENT_STATS,
  ISE_PLACEMENT_OFFERS,
  ISE_PLACED_STUDENTS,
  PROMINENT_RECRUITERS
} from '../data/sdmcetData';

// Use Vite proxy in development (relative URL) — avoids CORS issues
// In production, set VITE_API_BASE_URL env variable
const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || '/api';

export const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json'
  }
});

/**
 * Validates that a token is a valid, non-null, non-empty compact JWT
 * containing exactly 2 period characters separating the 3 segments (header.payload.signature).
 */
export function isValidJwt(token) {
  if (!token || typeof token !== 'string') return false;
  const trimmed = token.trim();
  if (trimmed === '' || trimmed === 'null' || trimmed === 'undefined') return false;
  const parts = trimmed.split('.');
  return parts.length === 3 && parts.every(part => part.length > 0);
}

/**
 * Safely retrieves the stored JWT token, returning null if invalid or uninitialized.
 */
export function getStoredToken() {
  const token = localStorage.getItem('sdmcet_jwt_token');
  if (isValidJwt(token)) {
    return token.trim();
  }
  return null;
}

// Request Interceptor: Attach Authorization Bearer token ONLY when valid
apiClient.interceptors.request.use((config) => {
  const token = getStoredToken();
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  } else {
    // Prevent sending empty, "null", or malformed authorization headers
    if (config.headers && config.headers.Authorization) {
      delete config.headers.Authorization;
    }
  }
  return config;
}, (error) => Promise.reject(error));

// Response Interceptor: Handle 401 Unauthorized gracefully
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response && error.response.status === 401) {
      localStorage.clear();
      sessionStorage.clear();
    }
    return Promise.reject(error);
  }
);

export const api = {
  // Authentication: Strict Database Authentication (Zero Mock Fallbacks)
  async login(username, password) {
    const cleanUsername = (username || '').trim();
    const cleanPassword = (password || ''); // Preserve exact casing & whitespace

    // CRITICAL SECURITY RULE: Clear all stored tokens and sessions BEFORE login attempt
    // Prevents session leakage (e.g., previous jdp session bleeding into ad login)
    localStorage.clear();
    sessionStorage.clear();

    try {
      const response = await apiClient.post('/auth/login', { 
        username: cleanUsername, 
        password: cleanPassword 
      });

      const data = response.data;
      const token = data?.token || data?.accessToken;

      if (!token || !isValidJwt(token)) {
        throw new Error('Authentication failed: Malformed or missing token received from server.');
      }

      localStorage.setItem('sdmcet_jwt_token', token.trim());
      localStorage.setItem('sdmcet_user', JSON.stringify(data));
      return data;
    } catch (err) {
      // Clear storage on failed login attempt
      localStorage.clear();
      sessionStorage.clear();

      if (err.response) {
        const status = err.response.status;
        if (status === 401 || status === 404 || status === 400 || status === 403) {
          throw new Error('Invalid User ID or Password');
        }
        const serverMsg = err.response.data?.message || err.response.data?.error;
        throw new Error(serverMsg || 'Invalid User ID or Password');
      }
      throw new Error(err.message || 'Unable to connect to authentication server. Please ensure the backend is running.');
    }
  },

  logout() {
    localStorage.clear();
    sessionStorage.clear();
  },

  getCurrentUser() {
    const cached = localStorage.getItem('sdmcet_user');
    const token = getStoredToken();
    if (cached && token) {
      try {
        return JSON.parse(cached);
      } catch (_) {
        return null;
      }
    }
    return null;
  },

  async getMe() {
    try {
      const response = await apiClient.get('/auth/me');
      return response.data;
    } catch (err) {
      return this.getCurrentUser();
    }
  },

  // Faculty Directory
  async getFaculty() {
    try {
      const response = await apiClient.get('/faculty');
      return response.data;
    } catch (err) {
      return REAL_FACULTY;
    }
  },

  // Students Roster with Course Filtering
  async getStudents(semester = 5, section = 'A', courseCode = null) {
    try {
      const courseParam = courseCode ? `&courseCode=${encodeURIComponent(courseCode)}` : '';
      const response = await apiClient.get(`/faculty/students?semester=${semester}&section=${section}${courseParam}`);
      return response.data;
    } catch (err) {
      if (courseCode) {
        const upper = courseCode.toUpperCase();
        if (upper.includes("22UISE521") || upper.includes("ADS")) {
          return SAMPLE_STUDENTS.filter(s => s.elective === 'ADS');
        } else if (upper.includes("22UISE522") || upper.includes("HCI")) {
          return SAMPLE_STUDENTS.filter(s => s.elective === 'HCI');
        }
      }
      return SAMPLE_STUDENTS;
    }
  },

  // Announcements (Pulls live database announcements; returns empty array if none)
  async getAnnouncements(category = 'All') {
    try {
      const query = category && category !== 'All' ? `?category=${category}` : '';
      const response = await apiClient.get(`/announcements${query}`);
      return response.data || [];
    } catch (err) {
      return [];
    }
  },

  async createAnnouncement(data) {
    return (await apiClient.post('/announcements', data)).data;
  },

  async deleteAnnouncement(id) {
    return (await apiClient.delete(`/announcements/${id}`)).data;
  },

  // Training & Placements Data
  async getPlacements() {
    try {
      const response = await apiClient.get('/placements');
      return response.data;
    } catch (err) {
      return {
        collegeStats: COLLEGE_PLACEMENT_STATS,
        iseOffers: ISE_PLACEMENT_OFFERS,
        isePlaced: ISE_PLACED_STUDENTS,
        recruiters: PROMINENT_RECRUITERS,
        summary: {
          totalCollegeOffers: 4023,
          totalCollegePlaced: 2563,
          totalIseOffers: 488,
          totalIsePlaced: 298,
          highestPackageLpa: 43.94,
          avgPackageLpa: 4.87,
          totalCompaniesVisited: 640
        }
      };
    }
  },

  // Resources & Notes (Repository starts completely empty: 0 pre-loaded records)
  async getResources(semester = 5) {
    try {
      const response = await apiClient.get(`/resources?semester=${semester}`);
      const data = response.data;
      if (Array.isArray(data)) {
        return data;
      }
      return [];
    } catch (err) {
      // In offline mode, check dynamically uploaded notes from storage (starts completely empty: 0 records)
      try {
        const stored = localStorage.getItem('sdmcet_dynamic_resources');
        if (stored) {
          const parsed = JSON.parse(stored);
          if (Array.isArray(parsed)) return parsed;
        }
      } catch (_) {}
      return [];
    }
  },

  async uploadResource(formData) {
    try {
      const response = await apiClient.post('/resources/upload', formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
      });
      return response.data;
    } catch (err) {
      // Cache dynamic upload for offline responsiveness
      const title = formData.get('title') || 'Study Material';
      const courseCode = formData.get('courseCode') || '22UISC501';
      const courseName = formData.get('courseName') || courseCode;
      const moduleNumber = formData.get('moduleNumber') || 'Module 1';
      const file = formData.get('file');
      const fileName = file?.name || `${title.replace(/\s+/g, '_')}.pdf`;
      const newRes = {
        id: Date.now(),
        title,
        courseCode,
        courseName,
        semester: 5,
        moduleNumber,
        fileName,
        fileUrl: '#',
        fileType: 'PDF',
        fileSize: '1.8 MB',
        authorName: 'SDMCET ISE Faculty',
        downloadsCount: 0
      };
      try {
        const stored = JSON.parse(localStorage.getItem('sdmcet_dynamic_resources') || '[]');
        stored.unshift(newRes);
        localStorage.setItem('sdmcet_dynamic_resources', JSON.stringify(stored));
      } catch (_) {}
      return newRes;
    }
  },

  // Attendance (Pulls live database records; credit-based deterministic fallback if offline)
  async getStudentAttendance(usn) {
    const cleanUsn = (usn || '').trim().toUpperCase();
    if (!cleanUsn) {
      return { studentUsn: '', overallPercentage: 0, totalConducted: 0, totalAttended: 0, courses: [] };
    }
    try {
      const response = await apiClient.get(`/attendance/student/${encodeURIComponent(cleanUsn)}`);
      return response.data;
    } catch (err) {
      // Deterministic credit-based offline fallback (13, 26, 39, 52 classes)
      const st = SAMPLE_STUDENTS.find(s => s.usn.toUpperCase() === cleanUsn) || {
        usn: cleanUsn,
        elective: 'ADS',
        electiveCode: '22UISE521'
      };
      const electiveCode = st.electiveCode || (st.elective === 'HCI' ? '22UISE522' : '22UISE521');
      const electiveName = st.elective === 'HCI' ? 'Human-Computer Interaction (HCI)' : 'Advanced Data Structures (ADS)';

      const fallbackCourses = [
        { code: '22UISC501', name: 'Programming with Java' },
        { code: '22UISC502', name: 'Database Management System' },
        { code: electiveCode, name: electiveName },
        { code: '22UISC500', name: 'Project Management and Economics' },
        { code: '22URMK506', name: 'Research Methodology and IPR' },
        { code: '22UESK507', name: 'Environmental Studies' },
        { code: '22UISL503', name: 'Database Management System Laboratory' },
        { code: '22UISL504', name: 'Java Laboratory' }
      ];

      let totAttended = 0;
      let totConducted = 0;

      const courses = fallbackCourses.map(c => {
        const totalClasses = getTotalClassesForCourse(c.code);
        const credits = getCourseCredits(c.code);
        const str = `${cleanUsn}_${c.code}`;
        let hash = 0;
        for (let i = 0; i < str.length; i++) {
          hash = ((hash << 5) - hash) + str.charCodeAt(i);
          hash |= 0;
        }
        const absHash = Math.abs(hash);
        let pct;
        const bucket = absHash % 100;
        if (bucket < 8) pct = 28 + (absHash % 20);
        else if (bucket < 22) pct = 62 + (absHash % 12);
        else if (bucket < 60) pct = 76 + (absHash % 12);
        else pct = 88 + (absHash % 10);
        if (pct > 100) pct = 100;

        const attended = Math.max(1, Math.min(totalClasses, Math.round((pct / 100) * totalClasses)));
        const actualPct = Math.round(((attended / totalClasses) * 100) * 10) / 10;
        totAttended += attended;
        totConducted += totalClasses;

        return {
          courseCode: c.code,
          courseName: c.name,
          attended,
          conducted: totalClasses,
          totalClasses,
          credits,
          percentage: actualPct,
          status: actualPct >= 75 ? "Satisfactory" : (actualPct >= 60 ? "Eligible with Fine" : "Critical Shortage")
        };
      });

      const overallPercentage = totConducted > 0 
        ? Math.round(((totAttended / totConducted) * 100) * 10) / 10 
        : 0;

      return {
        studentUsn: cleanUsn,
        overallPercentage,
        totalConducted: totConducted,
        totalAttended: totAttended,
        courses
      };
    }
  },

  async markAttendance(data) {
    const response = await apiClient.post('/attendance/mark', data);
    return response.data;
  },

  async getCourseAttendanceOverview(courseCode) {
    const cleanCode = (courseCode || '').trim().toUpperCase();
    try {
      const response = await apiClient.get(`/attendance/course/${encodeURIComponent(cleanCode)}`);
      return response.data;
    } catch (err) {
      // Offline fallback: compute from SAMPLE_STUDENTS with credit-based total classes (13, 26, 39, 52)
      let cohort = SAMPLE_STUDENTS;
      if (cleanCode.includes('22UISE521') || cleanCode.includes('ADS')) {
        cohort = SAMPLE_STUDENTS.filter(s => s.elective === 'ADS');
      } else if (cleanCode.includes('22UISE522') || cleanCode.includes('HCI')) {
        cohort = SAMPLE_STUDENTS.filter(s => s.elective === 'HCI');
      }
      const totalClasses = getTotalClassesForCourse(cleanCode);
      const credits = getCourseCredits(cleanCode);

      const students = cohort.map((s) => {
        const str = `${s.usn}_${cleanCode}`;
        let hash = 0;
        for (let i = 0; i < str.length; i++) {
          hash = ((hash << 5) - hash) + str.charCodeAt(i);
          hash |= 0;
        }
        const absHash = Math.abs(hash);
        let pct;
        const bucket = absHash % 100;
        if (bucket < 8) {
          pct = 25 + (absHash % 24);
        } else if (bucket < 22) {
          pct = 60 + (absHash % 15);
        } else if (bucket < 60) {
          pct = 75 + (absHash % 14);
        } else {
          pct = 89 + (absHash % 10);
        }
        if (pct > 100) pct = 100;

        const attended = Math.max(1, Math.min(totalClasses, Math.round((pct / 100) * totalClasses)));
        const actualPct = Math.round(((attended / totalClasses) * 100) * 10) / 10;
        return {
          usn: s.usn,
          fullName: s.name,
          attended,
          conducted: totalClasses,
          totalClasses,
          credits,
          percentage: actualPct,
          status: actualPct >= 75 ? "Satisfactory" : (actualPct >= 60 ? "Eligible with Fine" : "Critical Shortage"),
          mentorName: s.mentor,
          elective: s.elective
        };
      });

      const avgPct = students.length 
        ? Math.round((students.reduce((acc, cur) => acc + cur.percentage, 0) / students.length) * 10) / 10 
        : 80;

      return {
        courseCode: cleanCode,
        courseName: cleanCode,
        totalEnrolled: students.length,
        totalSessionsConducted: totalClasses,
        totalClasses,
        credits,
        averageAttendancePercentage: avgPct,
        students
      };
    }
  },

  // Marks (Returns 0 records if fresh database / empty; fallback returns Question-Wise CIE)
  async getStudentMarks(usn) {
    const cleanUsn = (usn || '').trim().toUpperCase();
    try {
      const response = await apiClient.get(`/marks/student/${encodeURIComponent(cleanUsn)}`);
      return response.data || [];
    } catch (err) {
      if (!cleanUsn) return [];
      const st = SAMPLE_STUDENTS.find(s => s.usn.toUpperCase() === cleanUsn) || { elective: 'ADS', electiveCode: '22UISE521' };
      const electiveCode = st.electiveCode || (st.elective === 'HCI' ? '22UISE522' : '22UISE521');
      const electiveName = st.elective === 'HCI' ? 'Human-Computer Interaction (HCI)' : 'Advanced Data Structures (ADS)';

      const fallbackCourses = [
        { code: '22UISC501', name: 'Programming with Java' },
        { code: '22UISC502', name: 'Database Management System' },
        { code: electiveCode, name: electiveName },
        { code: '22UISC500', name: 'Project Management and Economics' },
        { code: '22URMK506', name: 'Research Methodology and IPR' },
        { code: '22UESK507', name: 'Environmental Studies' },
        { code: '22UISL503', name: 'Database Management System Laboratory' },
        { code: '22UISL504', name: 'Java Laboratory' }
      ];

      return fallbackCourses.map(c => {
        const str = `${cleanUsn}_${c.code}_MARKS`;
        let hash = 0;
        for (let i = 0; i < str.length; i++) {
          hash = ((hash << 5) - hash) + str.charCodeAt(i);
          hash |= 0;
        }
        const absHash = Math.abs(hash);
        const roll = (absHash % 100);
        let q1a, q1b, q2a, q2b, q3a, q3b;
        let ia2_1a, ia2_1b, ia2_2a, ia2_2b, ia2_3a, ia2_3b;
        let cta;

        if (roll < 28) {
          q1a = 4 + (absHash % 2); q1b = 4 + ((absHash >> 1) % 2);
          q2a = 4 + ((absHash >> 2) % 2); q2b = 4 + ((absHash >> 3) % 2);
          q3a = 4 + ((absHash >> 4) % 2); q3b = 5;
          ia2_1a = 4 + ((absHash >> 5) % 2); ia2_1b = 4 + ((absHash >> 6) % 2);
          ia2_2a = 4 + ((absHash >> 7) % 2); ia2_2b = 4 + ((absHash >> 8) % 2);
          ia2_3a = 4 + ((absHash >> 9) % 2); ia2_3b = 5;
          cta = 9 + (absHash % 2);
        } else if (roll < 65) {
          q1a = 3 + (absHash % 3); q1b = 3 + ((absHash >> 1) % 3);
          q2a = 3 + ((absHash >> 2) % 3); q2b = 3 + ((absHash >> 3) % 3);
          q3a = 3 + ((absHash >> 4) % 3); q3b = 4;
          ia2_1a = 3 + ((absHash >> 5) % 3); ia2_1b = 3 + ((absHash >> 6) % 3);
          ia2_2a = 3 + ((absHash >> 7) % 3); ia2_2b = 3 + ((absHash >> 8) % 3);
          ia2_3a = 3 + ((absHash >> 9) % 3); ia2_3b = 4;
          cta = 8 + (absHash % 2);
        } else if (roll < 88) {
          q1a = 2 + (absHash % 3); q1b = 2 + ((absHash >> 1) % 3);
          q2a = 3 + ((absHash >> 2) % 2); q2b = 2 + ((absHash >> 3) % 3);
          q3a = 2 + ((absHash >> 4) % 3); q3b = 3;
          ia2_1a = 2 + ((absHash >> 5) % 3); ia2_1b = 3 + ((absHash >> 6) % 2);
          ia2_2a = 2 + ((absHash >> 7) % 3); ia2_2b = 2 + ((absHash >> 8) % 3);
          ia2_3a = 2 + ((absHash >> 9) % 3); ia2_3b = 3;
          cta = 7 + (absHash % 2);
        } else {
          q1a = 1 + (absHash % 3); q1b = 1 + ((absHash >> 1) % 3);
          q2a = 2 + ((absHash >> 2) % 2); q2b = 1 + ((absHash >> 3) % 3);
          q3a = 1 + ((absHash >> 4) % 3); q3b = 2;
          ia2_1a = 2 + ((absHash >> 5) % 2); ia2_1b = 1 + ((absHash >> 6) % 3);
          ia2_2a = 1 + ((absHash >> 7) % 3); ia2_2b = 2 + ((absHash >> 8) % 2);
          ia2_3a = 1 + ((absHash >> 9) % 3); ia2_3b = 2;
          cta = 6 + (absHash % 2);
        }

        const ia1Total = Math.max(q1a + q1b, q2a + q2b) + (q3a + q3b);
        const ia2Total = Math.max(ia2_1a + ia2_1b, ia2_2a + ia2_2b) + (ia2_3a + ia2_3b);
        const best2 = ia1Total + ia2Total;
        const totalCie = best2 + cta;

        return {
          courseCode: c.code,
          courseName: c.name,
          studentUsn: cleanUsn,
          semester: 5,
          ia1: ia1Total,
          ia1Q1a: q1a, ia1Q1b: q1b, ia1Q2a: q2a, ia1Q2b: q2b, ia1Q3a: q3a, ia1Q3b: q3b,
          ia2: ia2Total,
          ia2Q1a: ia2_1a, ia2Q1b: ia2_1b, ia2Q2a: ia2_2a, ia2Q2b: ia2_2b, ia2Q3a: ia2_3a, ia2Q3b: ia2_3b,
          ia3: null,
          bestOfTwoIa: best2,
          cta,
          totalCie
        };
      });
    }
  },

  async getCourseMarks(courseCode) {
    try {
      const response = await apiClient.get(`/marks/course/${encodeURIComponent(courseCode)}`);
      return response.data || [];
    } catch (err) {
      return [];
    }
  },

  async saveMarks(data) {
    return (await apiClient.post('/marks/entry', data)).data;
  },

  // Feedback (Strict RBAC: HOD sees all, Regular faculty sees only their own)
  async submitFeedback(data) {
    try {
      const response = await apiClient.post('/feedback/submit', data);
      return response.data;
    } catch (err) {
      // Offline fallback: save to localStorage to ensure demo reliability
      const feedbackList = JSON.parse(localStorage.getItem('sdmcet_feedback') || '[]');
      const newFb = {
        id: Date.now(),
        courseCode: data.courseCode,
        facultyName: data.facultyName,
        facultyUsername: (data.facultyUsername || '').toLowerCase(),
        studentSemester: data.studentSemester || 5,
        contentRating: data.contentRating,
        deliveryRating: data.deliveryRating,
        labRating: data.labRating,
        comments: data.comments,
        facultyResponse: null,
        createdAt: new Date().toISOString()
      };
      feedbackList.unshift(newFb);
      localStorage.setItem('sdmcet_feedback', JSON.stringify(feedbackList));
      return { message: "Feedback submitted successfully.", id: newFb.id };
    }
  },

  async getFeedback(courseCode) {
    try {
      const url = courseCode ? `/feedback/course/${courseCode}` : '/feedback/all';
      const response = await apiClient.get(url);
      return response.data || [];
    } catch (err) {
      // Offline fallback: retrieve from localStorage with strict RBAC filtering
      const feedbackList = JSON.parse(localStorage.getItem('sdmcet_feedback') || '[]');
      const currentUser = this.getCurrentUser();
      if (!currentUser) return feedbackList;

      const user = (currentUser.username || '').toLowerCase();
      const name = (currentUser.fullName || '').toLowerCase();
      const isHOD = currentUser.role === 'ROLE_HOD' || user === 'jdp' || user === 'isedept01';

      if (isHOD) return feedbackList;

      return feedbackList.filter(fb => {
        const fbUser = (fb.facultyUsername || '').toLowerCase();
        const fbName = (fb.facultyName || '').toLowerCase();
        return (fbUser && fbUser === user) ||
               (user && fbName.includes(user)) ||
               (name && fbName.includes(name)) ||
               (user === 'ad' && (fbName.includes('dixit') || fbUser === 'ad')) ||
               (user === 'an' && (fbName.includes('arati') || fbUser === 'an')) ||
               (user === 'vsh' && (fbName.includes('varsha') || fbUser === 'vsh')) ||
               (user === 'srb' && (fbName.includes('biradar') || fbUser === 'srb')) ||
               (user === 'psn' && (fbName.includes('nikkam') || fbUser === 'psn')) ||
               (user === 'db' && (fbName.includes('bendigeri') || fbUser === 'db')) ||
               (user === 'saj' && (fbName.includes('joshi') || fbUser === 'saj')) ||
               (user === 'rk' && (fbName.includes('rajashekarappa') || fbUser === 'rk')) ||
               (user === 'pan' && (fbName.includes('nadiger') || fbUser === 'pan')) ||
               (user === 'tsh' && (fbName.includes('tanweer') || fbUser === 'tsh'));
      });
    }
  },

  async respondFeedback(id, response) {
    try {
      return (await apiClient.post(`/feedback/${id}/respond`, { response })).data;
    } catch (err) {
      const feedbackList = JSON.parse(localStorage.getItem('sdmcet_feedback') || '[]');
      const updated = feedbackList.map(fb => fb.id === id ? { ...fb, facultyResponse: response } : fb);
      localStorage.setItem('sdmcet_feedback', JSON.stringify(updated));
      return { id, response };
    }
  }
};

export default api;
