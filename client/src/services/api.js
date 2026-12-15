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
  ISE_STUDENT_PLACEMENTS,
  PROMINENT_RECRUITERS
} from '../data/sdmcetData';

// Use Vite proxy in development (relative URL) — avoids CORS issues
// In production, set VITE_API_BASE_URL env variable
const API_BASE_URL = (import.meta.env.VITE_API_BASE_URL || '/api').replace(/\/+$/, '');
const API_ORIGIN = /^https?:\/\//i.test(API_BASE_URL)
  ? API_BASE_URL.replace(/\/api$/i, '')
  : '';

export function resolveBackendUrl(url) {
  if (!url || typeof url !== 'string') return '#';
  const trimmed = url.trim();
  if (!trimmed || trimmed === '#') return '#';
  if (/^https?:\/\//i.test(trimmed)) return trimmed;
  if (trimmed.startsWith('/api/')) {
    return API_ORIGIN ? `${API_ORIGIN}${trimmed}` : trimmed;
  }
  if (trimmed.startsWith('/')) {
    return `${API_BASE_URL}${trimmed}`;
  }
  return `${API_BASE_URL}/${trimmed}`;
}

export const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 65000,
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
  // Let Axios/Browser compute exact multipart boundary when uploading FormData
  if (typeof FormData !== 'undefined' && config.data instanceof FormData && config.headers) {
    delete config.headers['Content-Type'];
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
      if (typeof window !== 'undefined') {
        window.dispatchEvent(new Event('sdmcet-auth-expired'));
      }
    }
    return Promise.reject(error);
  }
);

export const api = {
  async warmUpBackend() {
    try {
      await apiClient.get('/health', { timeout: 65000 });
    } catch (_) {}
  },

  // Authentication: Strict Database Authentication (Zero Mock Fallbacks)
  async login(username, password) {
    const cleanUsername = (username || '').trim();
    const cleanPassword = (password || ''); // Preserve exact casing & whitespace

    // CRITICAL SECURITY RULE: Clear all stored tokens and sessions BEFORE login attempt
    // Prevents session leakage (e.g., previous jagadeesh session bleeding into anita login)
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
        studentPlacements: ISE_STUDENT_PLACEMENTS,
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
      return Array.isArray(data) ? data : [];
    } catch (err) {
      return [];
    }
  },

  async uploadResource(formData) {
    try {
      const response = await apiClient.post('/resources/upload', formData);
      return response.data;
    } catch (err) {
      const serverMsg = err.response?.data?.message || err.response?.data?.error;
      throw new Error(serverMsg || err.message || 'Failed to upload study material to server.');
    }
  },

  async deleteResource(id) {
    return (await apiClient.delete(`/resources/${id}`)).data;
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
        const isOneCreditDirect = getCourseCredits(c.code) === 1;

        return {
          courseCode: c.code,
          courseName: c.name,
          studentUsn: cleanUsn,
          semester: 5,
          ia1: ia1Total,
          ia1Q1a: isOneCreditDirect ? null : q1a, ia1Q1b: isOneCreditDirect ? null : q1b,
          ia1Q2a: isOneCreditDirect ? null : q2a, ia1Q2b: isOneCreditDirect ? null : q2b,
          ia1Q3a: isOneCreditDirect ? null : q3a, ia1Q3b: isOneCreditDirect ? null : q3b,
          ia2: ia2Total,
          ia2Q1a: isOneCreditDirect ? null : ia2_1a, ia2Q1b: isOneCreditDirect ? null : ia2_1b,
          ia2Q2a: isOneCreditDirect ? null : ia2_2a, ia2Q2b: isOneCreditDirect ? null : ia2_2b,
          ia2Q3a: isOneCreditDirect ? null : ia2_3a, ia2Q3b: isOneCreditDirect ? null : ia2_3b,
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
    const response = await apiClient.post('/feedback/submit', data);
    return response.data;
  },

  async getFeedback(courseCode) {
    const url = courseCode ? `/feedback/course/${courseCode}` : '/feedback/all';
    const response = await apiClient.get(url);
    return response.data || [];
  },

  async respondFeedback(id, response) {
    return (await apiClient.post(`/feedback/${id}/respond`, { response })).data;
  }
};

export default api;
