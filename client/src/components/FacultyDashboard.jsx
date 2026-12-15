import React, { useState, useEffect, useRef } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { 
  Users, 
  CheckCircle2, 
  XCircle, 
  Award, 
  FileUp, 
  Bell, 
  MessageSquare, 
  Calendar, 
  Save, 
  Plus, 
  Send, 
  Layers, 
  Search, 
  Sparkles,
  Check,
  X,
  ShieldCheck,
  Clock,
  ChevronRight,
  Filter,
  GraduationCap,
  SlidersHorizontal,
  UserCheck,
  CheckSquare,
  RefreshCw,
  Eye,
  BookOpen,
  Download,
  Trash2,
  AlertCircle
} from 'lucide-react';
import api, { resolveBackendUrl } from '../services/api';
import { SAMPLE_STUDENTS, getCourseCredits, getTotalClassesForCourse, isLabMaterial, filterStudyResources } from '../data/sdmcetData';
import {
  buildFacultyAttendanceWorkbook,
  buildFacultyMarksWorkbook,
  downloadWorkbookAsXls
} from '../utils/excelExport';

export default function FacultyDashboard({ currentUser, onAnnouncementsChange }) {
  const [activeSection, setActiveSection] = useState('attendance');
  const [statusMessage, setStatusMessage] = useState({ text: '', type: '' });

  // Detect faculty persona & role
  const username = (currentUser.username || '').toLowerCase();
  const fullName = (currentUser.fullName || '').toLowerCase();
  const isHOD = currentUser.role === 'ROLE_HOD' || username === 'jagadeesh';
  const isArtiMam = username === 'arati' || username.includes('arti') || fullName.includes('arati');
  const isVarshaMam = username === 'varsha' || fullName.includes('varsha');
  const isSajSir = username === 'sachidanand' || fullName.includes('sachidanand');
  const isTanweerSir = username === 'tanweer' || username.includes('tanwir') || fullName.includes('tanweer');
  const isBiradarSir = username === 'sangappa' || fullName.includes('biradar');
  const isPratibhaMam = username === 'pratibha' || fullName.includes('pratibha');
  const isDixitMam = username === 'anita' || fullName.includes('anita');
  const isRajashekarappa = username === 'rajashekarappa' || fullName.includes('rajashekarappa');
  const isDeepaMam = username === 'deepa' || fullName.includes('deepa');
  const isPushpalathaMam = username === 'pushpalatha' || fullName.includes('pushpalatha');

  // Available courses based on Strict RBAC
  const getPermittedCourses = () => {
    if (isHOD) {
      return [
        { code: '22URMK506', name: 'Research Methodology and IPR (22URMK506)' },
        { code: '22UESK507', name: 'Environmental Studies (22UESK507)' },
        { code: '22UISE521', name: 'Advanced Data Structures (ADS) [34 Students]' },
        { code: '22UISE522', name: 'Human-Computer Interaction (HCI) [35 Students]' },
        { code: '22UISC500', name: 'Project Management and Economics (PME)' },
        { code: '22UISC501', name: 'Programming with Java' },
        { code: '22UISC502', name: 'Database Management System (DBMS)' },
        { code: '22UISL503', name: 'Database Management System Laboratory' },
        { code: '22UISL504', name: 'Java Laboratory' }
      ];
    }
    if (isSajSir) {
      return [
        { code: '22URMK506', name: 'Research Methodology and IPR (22URMK506)' },
        { code: '22UISL503', name: 'DBMS Laboratory (22UISL503)' }
      ];
    }
    if (isTanweerSir) {
      return [
        { code: '22UESK507', name: 'Environmental Studies (22UESK507)' }
      ];
    }
    if (isArtiMam) {
      return [
        { code: '22UISE521', name: 'Advanced Data Structures (ADS) [34 Students]' },
        { code: '22UISL504', name: 'Java Laboratory' }
      ];
    }
    if (isVarshaMam) {
      return [
        { code: '22UISE522', name: 'Human-Computer Interaction (HCI) [35 Students]' }
      ];
    }
    if (isBiradarSir) {
      return [
        { code: '22UISC500', name: 'Project Management and Economics' },
        { code: '22UISL504', name: 'Java Laboratory' }
      ];
    }
    if (isPratibhaMam) {
      return [
        { code: '22UISC501', name: 'Programming with Java' },
        { code: '22UISL504', name: 'Java Laboratory' }
      ];
    }
    if (isDixitMam) {
      return [
        { code: '22UISC502', name: 'Database Management System' },
        { code: '22UISL503', name: 'DBMS Laboratory' }
      ];
    }
    if (isRajashekarappa) {
      return [{ code: '22URMK506', name: 'Research Methodology and IPR' }];
    }
    if (isDeepaMam) {
      return [{ code: '22UISC502', name: 'Database Management System' }];
    }
    if (isPushpalathaMam) {
      return [{ code: '22UISL503', name: 'DBMS Laboratory' }];
    }
    // Default fallback
    return [
      { code: '22URMK506', name: 'Research Methodology and IPR (22URMK506)' },
      { code: '22UESK507', name: 'Environmental Studies (22UESK507)' },
      { code: '22UISE521', name: 'Advanced Data Structures (ADS) [34 Students]' },
      { code: '22UISE522', name: 'Human-Computer Interaction (HCI) [35 Students]' },
      { code: '22UISC500', name: 'Project Management and Economics' }
    ];
  };

  const permittedCourses = getPermittedCourses();
  const defaultCourse = permittedCourses[0]?.code || '22UISE521';

  // 1. Attendance State
  const [selectedCourse, setSelectedCourse] = useState(defaultCourse);
  const [sessionDate, setSessionDate] = useState(new Date().toISOString().split('T')[0]);
  const [hourPeriod, setHourPeriod] = useState('Hour 1 (09:00 - 10:00 AM)');
  const [students, setStudents] = useState([]);
  const [attendanceState, setAttendanceState] = useState({});
  const [attendanceViewMode, setAttendanceViewMode] = useState('overview'); // 'overview' | 'mark'
  const [attendanceOverview, setAttendanceOverview] = useState(null);
  const [overviewSearch, setOverviewSearch] = useState('');
  const [overviewCondition, setOverviewCondition] = useState('all'); // 'all', '<', '>'
  const [overviewThreshold, setOverviewThreshold] = useState(75);
  const [loadingOverview, setLoadingOverview] = useState(false);

  // 2. Marks Entry State (Question-Wise for 2-4 credit theory; Direct /20 for 1-credit ES & Labs)
  const [marksCourse, setMarksCourse] = useState(defaultCourse);
  const isOneCreditMarksCourse = getCourseCredits(marksCourse) === 1;
  const [assessmentType, setAssessmentType] = useState('IA1'); // IA1, IA2, IA3, CTA
  const [marksStudents, setMarksStudents] = useState([]);
  const [marksState, setMarksState] = useState({});
  const [subMarksState, setSubMarksState] = useState({});
  const [ctaMarksState, setCtaMarksState] = useState({});
  const [rawCourseMarks, setRawCourseMarks] = useState([]);
  const [existingIaUsns, setExistingIaUsns] = useState({});
  const [dirtyMarksUsns, setDirtyMarksUsns] = useState(() => new Set());
  const [submittingAttendance, setSubmittingAttendance] = useState(false);
  const [submittingMarks, setSubmittingMarks] = useState(false);

  // 3. Mentorship List State (69 Students)
  const [mentorsList, setMentorsList] = useState([]);
  const [mentorSearch, setMentorSearch] = useState('');
  const [mentorFilter, setMentorFilter] = useState('ALL');

  // 4. Upload Material State
  const [uploadTitle, setUploadTitle] = useState('');
  const [uploadCourse, setUploadCourse] = useState(defaultCourse);
  const [uploadModule, setUploadModule] = useState('Module 1');
  const [uploadFile, setUploadFile] = useState(null);
  const [uploadingMaterial, setUploadingMaterial] = useState(false);
  const uploadInputRef = useRef(null);
  const [facultyMaterials, setFacultyMaterials] = useState([]);
  const [materialCategory, setMaterialCategory] = useState('all'); // 'all' | 'lecture' | 'lab'
  const [materialSearch, setMaterialSearch] = useState('');

  // 5. Post Announcement State
  const [noticeTitle, setNoticeTitle] = useState('');
  const [noticeContent, setNoticeContent] = useState('');
  const [noticeCategory, setNoticeCategory] = useState('Academic');
  const [noticeUrgency, setNoticeUrgency] = useState('Normal');
  const [postingNotice, setPostingNotice] = useState(false);
  const [facultyAnnouncements, setFacultyAnnouncements] = useState([]);

  // 6. Feedback State
  const [feedbackList, setFeedbackList] = useState([]);
  const [replyText, setReplyText] = useState({});

  // Load roster and attendance overview whenever selected course changes
  useEffect(() => {
    loadClassStudents(selectedCourse);
    loadAttendanceOverview(selectedCourse);
  }, [selectedCourse]);

  // Load existing marks & marks cohort whenever marks course or assessment component changes
  useEffect(() => {
    loadMarksStudents(marksCourse);
    loadCourseMarks(marksCourse, assessmentType);
  }, [marksCourse, assessmentType]);

  // Load Mentorship directory, uploaded materials, and announcements once on mount
  useEffect(() => {
    loadMentorsList();
    loadFacultyMaterials();
    loadFacultyAnnouncements();
  }, []);

  const loadFacultyMaterials = async () => {
    try {
      const data = await api.getResources(5);
      setFacultyMaterials(data || []);
    } catch (_) {
      setFacultyMaterials([]);
    }
  };

  const loadFacultyAnnouncements = async () => {
    try {
      const data = await api.getAnnouncements();
      setFacultyAnnouncements(data || []);
    } catch (_) {
      setFacultyAnnouncements([]);
    }
  };

  useEffect(() => {
    loadFeedback();
  }, [currentUser]);

  const loadAttendanceOverview = async (courseCode) => {
    setLoadingOverview(true);
    try {
      const data = await api.getCourseAttendanceOverview(courseCode);
      setAttendanceOverview(data);
    } catch (_) {
    } finally {
      setLoadingOverview(false);
    }
  };

  const loadMentorsList = async () => {
    try {
      const data = await api.getStudents(5, 'A');
      if (data && data.length > 0) {
        setMentorsList(data);
      } else {
        setMentorsList(SAMPLE_STUDENTS);
      }
    } catch (_) {
      setMentorsList(SAMPLE_STUDENTS);
    }
  };

  const loadCourseMarks = async (courseCode, type) => {
    try {
      const marksData = await api.getCourseMarks(courseCode);
      setRawCourseMarks(Array.isArray(marksData) ? marksData : []);
      const subMap = {};
      const ctaMap = {};
      const simpleMap = {};
      const existingMap = { IA1: new Set(), IA2: new Set(), IA3: new Set(), CTA: new Set() };

      if (marksData && marksData.length > 0) {
        marksData.forEach(m => {
          const u = (m.studentUsn || '').trim().toUpperCase();
          if (m.ia1 != null) existingMap.IA1.add(u);
          if (m.ia2 != null) existingMap.IA2.add(u);
          if (m.ia3 != null) existingMap.IA3.add(u);
          if (m.cta != null) existingMap.CTA.add(u);

          if (type === 'IA1') {
            subMap[u] = {
              q1a: m.ia1Q1a ?? 0,
              q1b: m.ia1Q1b ?? 0,
              q2a: m.ia1Q2a ?? 0,
              q2b: m.ia1Q2b ?? 0,
              q3a: m.ia1Q3a ?? 0,
              q3b: m.ia1Q3b ?? 0
            };
            simpleMap[u] = m.ia1 ?? 0;
          } else if (type === 'IA2') {
            subMap[u] = {
              q1a: m.ia2Q1a ?? 0,
              q1b: m.ia2Q1b ?? 0,
              q2a: m.ia2Q2a ?? 0,
              q2b: m.ia2Q2b ?? 0,
              q3a: m.ia2Q3a ?? 0,
              q3b: m.ia2Q3b ?? 0
            };
            simpleMap[u] = m.ia2 ?? 0;
          } else if (type === 'IA3') {
            subMap[u] = {
              q1a: m.ia3Q1a ?? 0,
              q1b: m.ia3Q1b ?? 0,
              q2a: m.ia3Q2a ?? 0,
              q2b: m.ia3Q2b ?? 0,
              q3a: m.ia3Q3a ?? 0,
              q3b: m.ia3Q3b ?? 0
            };
            simpleMap[u] = m.ia3 ?? 0;
          }
          ctaMap[u] = m.cta ?? 0;
        });
      }

      setSubMarksState(subMap);
      setCtaMarksState(ctaMap);
      setMarksState(simpleMap);
      setExistingIaUsns(existingMap);
      setDirtyMarksUsns(new Set());
    } catch (_) {}
  };

  const loadMarksStudents = async (courseCode) => {
    try {
      const data = await api.getStudents(5, 'A', courseCode);
      setMarksStudents(data || []);
    } catch (err) {
      let fallbackList = SAMPLE_STUDENTS;
      if (courseCode.includes('22UISE521') || courseCode.includes('ADS')) {
        fallbackList = SAMPLE_STUDENTS.filter(s => s.elective === 'ADS');
      } else if (courseCode.includes('22UISE522') || courseCode.includes('HCI')) {
        fallbackList = SAMPLE_STUDENTS.filter(s => s.elective === 'HCI');
      }
      setMarksStudents(fallbackList);
    }
  };

  const loadClassStudents = async (courseCode) => {
    try {
      const data = await api.getStudents(5, 'A', courseCode);
      setStudents(data);
      // Initialize daily session attendance state
      const initialAtt = {};
      data.forEach(s => {
        initialAtt[s.usn] = true;
      });
      setAttendanceState(initialAtt);
    } catch (err) {
      let fallbackList = SAMPLE_STUDENTS;
      if (courseCode.includes('22UISE521') || courseCode.includes('ADS')) {
        fallbackList = SAMPLE_STUDENTS.filter(s => s.elective === 'ADS');
      } else if (courseCode.includes('22UISE522') || courseCode.includes('HCI')) {
        fallbackList = SAMPLE_STUDENTS.filter(s => s.elective === 'HCI');
      }
      setStudents(fallbackList);
      const initialAtt = {};
      fallbackList.forEach(s => {
        initialAtt[s.usn] = true;
      });
      setAttendanceState(initialAtt);
    }
  };

  const loadFeedback = async () => {
    try {
      const data = await api.getFeedback();
      setFeedbackList(data);
    } catch (_) {}
  };

  const showToast = (text, type = 'success') => {
    setStatusMessage({ text, type });
    setTimeout(() => setStatusMessage({ text: '', type: '' }), 4000);
  };

  // Submit Attendance Handler (Strict RBAC Enforced)
  const handleAttendanceSubmit = async (e) => {
    e.preventDefault();
    if (!students || students.length === 0) {
      showToast('No students loaded in the roster to mark attendance.', 'error');
      return;
    }

    setSubmittingAttendance(true);
    try {
      const studentRecords = students.map(st => {
        const isPres = attendanceState[st.usn] ?? true;
        return {
          usn: (st.usn || '').trim().toUpperCase(),
          isPresent: Boolean(isPres),
          present: Boolean(isPres),
          status: isPres ? 'PRESENT' : 'ABSENT'
        };
      });

      const res = await api.markAttendance({
        courseCode: selectedCourse.trim().toUpperCase(),
        courseName: getCourseName(selectedCourse),
        sessionDate,
        hourPeriod,
        studentRecords
      });

      const count = res?.count || studentRecords.length;
      showToast(`Attendance recorded successfully for ${count} students in ${selectedCourse}!`, 'success');
      loadAttendanceOverview(selectedCourse);
    } catch (err) {
      const msg = err.response?.data?.message || err.message || 'Failed to submit attendance to server.';
      showToast(msg, 'error');
    } finally {
      setSubmittingAttendance(false);
    }
  };

  // Save Marks Handler (Strict Question-Wise Pattern: Best of Q1 & Q2 + Q3 = Max 20 Marks | CTA Max 10)
  const handleMarksSubmit = async (e) => {
    e.preventDefault();
    const targetCohort = marksStudents.length > 0 ? marksStudents : students;
    if (!targetCohort || targetCohort.length === 0) {
      showToast('No enrolled students loaded for this course.', 'error');
      return;
    }

    setSubmittingMarks(true);
    try {
      const existingForType = existingIaUsns[assessmentType] || new Set();
      let studentScores = [];

      if (assessmentType === 'CTA') {
        studentScores = targetCohort.map(st => {
          const u = (st.usn || '').trim().toUpperCase();
          const ctaScore = Math.min(10, Math.max(0, Math.round(Number(ctaMarksState[u] ?? 0))));
          return { usn: u, score: ctaScore };
        });
      } else if (isOneCreditMarksCourse) {
        targetCohort.forEach(st => {
          const u = (st.usn || '').trim().toUpperCase();
          const directScore = Math.min(20, Math.max(0, Math.round(Number(marksState[u] ?? 0))));

          if (dirtyMarksUsns.has(u) || existingForType.has(u) || directScore > 0) {
            studentScores.push({
              usn: u,
              score: directScore
            });
          }
        });
      } else {
        targetCohort.forEach(st => {
          const u = (st.usn || '').trim().toUpperCase();
          const sub = subMarksState[u] || { q1a: 0, q1b: 0, q2a: 0, q2b: 0, q3a: 0, q3b: 0 };
          const q1 = (Number(sub.q1a) || 0) + (Number(sub.q1b) || 0);
          const q2 = (Number(sub.q2a) || 0) + (Number(sub.q2b) || 0);
          const bestChoice = Math.max(q1, q2);
          const q3 = (Number(sub.q3a) || 0) + (Number(sub.q3b) || 0);
          const calculatedTotal = bestChoice + q3;

          if (dirtyMarksUsns.has(u) || existingForType.has(u) || calculatedTotal > 0) {
            studentScores.push({
              usn: u,
              score: calculatedTotal,
              q1a: Number(sub.q1a) || 0,
              q1b: Number(sub.q1b) || 0,
              q2a: Number(sub.q2a) || 0,
              q2b: Number(sub.q2b) || 0,
              q3a: Number(sub.q3a) || 0,
              q3b: Number(sub.q3b) || 0
            });
          }
        });
      }

      if (studentScores.length === 0) {
        showToast(`Please enter marks for at least one student before saving ${assessmentType}.`, 'error');
        setSubmittingMarks(false);
        return;
      }

      await api.saveMarks({
        courseCode: marksCourse,
        courseName: getCourseName(marksCourse),
        semester: 5,
        assessmentType,
        studentScores
      });

      showToast(`CIE Marks for ${assessmentType} saved to database for ${studentScores.length} students!`, 'success');
      loadCourseMarks(marksCourse, assessmentType);
    } catch (err) {
      const msg = err.response?.data?.message || err.message || `Failed to save ${assessmentType} marks to server.`;
      showToast(msg, 'error');
    } finally {
      setSubmittingMarks(false);
    }
  };

  // Upload Material Handler
  const handleUploadSubmit = async (e) => {
    e.preventDefault();
    if (!uploadTitle.trim()) {
      showToast('Please provide a title for the study material.', 'error');
      return;
    }
    if (!uploadFile) {
      showToast('Please attach a valid PDF, PPTX, or DOCX file before uploading.', 'error');
      return;
    }

    setUploadingMaterial(true);
    try {
      const formData = new FormData();
      formData.append('title', uploadTitle.trim());
      formData.append('courseCode', uploadCourse);
      formData.append('courseName', getCourseName(uploadCourse));
      formData.append('semester', 5);
      formData.append('moduleNumber', uploadModule);
      formData.append('file', uploadFile);

      await api.uploadResource(formData);
      await loadFacultyMaterials();
      showToast(`Study material '${uploadTitle.trim()}' uploaded successfully!`, 'success');
      setUploadTitle('');
      setUploadFile(null);
      if (uploadInputRef.current) {
        uploadInputRef.current.value = '';
      }
    } catch (err) {
      const msg = err.response?.data?.message || err.message || 'Upload failed. Please check file size/connection and retry.';
      showToast(msg, 'error');
    } finally {
      setUploadingMaterial(false);
    }
  };

  const handleDeleteResource = async (id, title) => {
    try {
      await api.deleteResource(id);
      await loadFacultyMaterials();
      showToast(`Deleted material '${title}'.`, 'success');
    } catch (err) {
      showToast(err.response?.data?.message || err.message || 'Could not delete material.', 'error');
    }
  };

  // Post Announcement Handler
  const handleAnnouncementSubmit = async (e) => {
    e.preventDefault();
    if (!noticeTitle.trim() || !noticeContent.trim()) {
      showToast('Please enter both title and content for the announcement.', 'error');
      return;
    }

    setPostingNotice(true);
    try {
      await api.createAnnouncement({
        title: noticeTitle.trim(),
        content: noticeContent.trim(),
        category: noticeCategory,
        urgency: noticeUrgency
      });
      await loadFacultyAnnouncements();
      onAnnouncementsChange?.();
      showToast('Announcement posted to department notice board!', 'success');
      setNoticeTitle('');
      setNoticeContent('');
    } catch (err) {
      const msg = err.response?.data?.message || err.message || 'Failed to publish announcement to server.';
      showToast(msg, 'error');
    } finally {
      setPostingNotice(false);
    }
  };

  const handleDeleteAnnouncement = async (id, title) => {
    try {
      await api.deleteAnnouncement(id);
      await loadFacultyAnnouncements();
      onAnnouncementsChange?.();
      showToast(`Notice '${title}' deleted.`, 'success');
    } catch (err) {
      showToast(err.response?.data?.message || err.message || 'Failed to delete notice.', 'error');
    }
  };

  // Respond to Feedback Handler
  const handleReplyFeedback = async (id) => {
    const text = replyText[id];
    if (!text || !text.trim()) {
      showToast('Please type a response before clicking Reply.', 'error');
      return;
    }

    try {
      await api.respondFeedback(id, text.trim());
      showToast('Feedback response published!', 'success');
      loadFeedback();
      setReplyText({ ...replyText, [id]: '' });
    } catch (err) {
      showToast(err.response?.data?.message || err.message || 'Failed to publish feedback response.', 'error');
    }
  };

  const getCourseName = (code) => {
    const map = {
      '22UISE521': 'Advanced Data Structures (ADS)',
      '22UISE522': 'Human-Computer Interaction (HCI)',
      '22UISC500': 'Project Management and Economics',
      '22UISC501': 'Programming with Java',
      '22UISC502': 'Database Management System',
      '22UISL503': 'Database Management System Laboratory',
      '22UISL504': 'Java Laboratory',
      '22URMK506': 'Research Methodology and IPR',
      '22UESK507': 'Environmental Studies'
    };
    return map[code] || code;
  };

  const toggleAllAttendance = (status) => {
    const updated = {};
    students.forEach(s => {
      updated[s.usn] = status;
    });
    setAttendanceState(updated);
  };

  const handleDownloadAttendanceXls = (courseCode, credits, totalConducted, avgPct, list) => {
    const cleanCode = (courseCode || selectedCourse || 'COURSE').trim().toUpperCase();
    const wb = buildFacultyAttendanceWorkbook({
      courseCode: cleanCode,
      courseName: getCourseName(cleanCode),
      credits,
      totalConducted,
      averagePct: avgPct,
      students: list
    });
    downloadWorkbookAsXls(wb, `${cleanCode}_Attendance_Register.xls`);
  };

  const handleDownloadMarksXls = () => {
    const cleanCode = (marksCourse || defaultCourse || 'COURSE').trim().toUpperCase();
    const targetCohort = marksStudents.length > 0 ? marksStudents : students;
    const byUsn = new Map();
    (rawCourseMarks || []).forEach((m) => {
      if (m?.studentUsn) byUsn.set(m.studentUsn.trim().toUpperCase(), m);
    });

    const studentMarksRows = targetCohort.map((st) => {
      const u = (st.usn || '').trim().toUpperCase();
      const stored = byUsn.get(u) || {};
      const sub = subMarksState[u];
      const liveIaVal = isOneCreditMarksCourse
        ? marksState[u]
        : sub
          ? Math.max((Number(sub.q1a) || 0) + (Number(sub.q1b) || 0), (Number(sub.q2a) || 0) + (Number(sub.q2b) || 0)) +
            ((Number(sub.q3a) || 0) + (Number(sub.q3b) || 0))
          : undefined;

      const ia1 = assessmentType === 'IA1' && dirtyMarksUsns.has(u) && liveIaVal !== undefined ? liveIaVal : stored.ia1;
      const ia2 = assessmentType === 'IA2' && dirtyMarksUsns.has(u) && liveIaVal !== undefined ? liveIaVal : stored.ia2;
      const ia3 = assessmentType === 'IA3' && dirtyMarksUsns.has(u) && liveIaVal !== undefined ? liveIaVal : stored.ia3;
      const cta = ctaMarksState[u] !== undefined ? ctaMarksState[u] : stored.cta;

      return {
        usn: u,
        fullName: st.fullName || st.name || u,
        ia1,
        ia2,
        ia3,
        cta
      };
    });

    const wb = buildFacultyMarksWorkbook({
      courseCode: cleanCode,
      courseName: getCourseName(cleanCode),
      credits: getCourseCredits(cleanCode),
      studentMarksRows
    });
    downloadWorkbookAsXls(wb, `${cleanCode}_CIE_Marks_Report.xls`);
  };

  return (
    <div className="space-y-8 animate-fade-in">
      {/* Header Executive Banner */}
      <motion.div 
        initial={{ opacity: 0, y: 12 }}
        animate={{ opacity: 1, y: 0 }}
        className="relative overflow-hidden bg-[#111827] rounded-3xl p-6 sm:p-8 text-white border border-stone-800 shadow-xl flex flex-col md:flex-row md:items-center justify-between gap-5"
      >
        <div className="absolute top-0 right-0 w-72 h-72 bg-[#D95D39]/15 rounded-full blur-3xl pointer-events-none" />

        <div className="relative z-10 space-y-1.5">
          <div className="inline-flex items-center space-x-2 bg-white/10 px-3 py-1 rounded-full text-[11px] font-semibold text-stone-200 border border-white/15 mb-1">
            <span className="flex h-1.5 w-1.5 rounded-full bg-[#D95D39]"></span>
            <span>Faculty Management Console</span>
            <span className="text-stone-400">•</span>
            <span className="text-white">
              {isHOD ? 'HOD Oversight Console (Read-Only)' : isArtiMam ? 'Arti Mam (ADS Faculty Lead)' : isVarshaMam ? 'Varsha Mam (HCI Faculty Lead)' : 'Academic Faculty'}
            </span>
          </div>
          <h2 className="text-2xl sm:text-3xl font-extrabold text-white tracking-tight">
            Welcome, {currentUser.fullName || currentUser.username}
          </h2>
          <p className="text-xs text-stone-300">
            {isHOD 
              ? 'Read-Only Administrative Oversight: View all 69 students, attendance, CIE marks, mentors, materials & all faculty feedback (editing disabled).'
              : `Strict RBAC Active: Access restricted to students enrolled in your assigned curriculum.`}
          </p>
        </div>

        <div className="relative z-10 flex items-center space-x-3 bg-white/10 p-3.5 rounded-2xl border border-white/15 self-start md:self-center backdrop-blur-xs">
          <div className="text-right">
            <span className="text-[10px] text-stone-300 uppercase tracking-wider block font-semibold">Faculty Login ID</span>
            <span className="font-mono font-bold text-sm text-white">{currentUser.username}</span>
          </div>
        </div>
      </motion.div>

      {/* Toast Alert */}
      {statusMessage.text && (
        <motion.div 
          initial={{ opacity: 0, y: -8 }}
          animate={{ opacity: 1, y: 0 }}
          className={`p-4 rounded-2xl text-xs font-semibold flex items-center space-x-2 border shadow-xs ${
            statusMessage.type === 'error'
              ? 'bg-red-50 text-red-700 border-red-200'
              : 'bg-[#F4EFEA] text-[#111827] border-[#EADBCE]'
          }`}
        >
          {statusMessage.type === 'error' ? (
            <AlertCircle className="w-4 h-4 text-red-600 shrink-0" />
          ) : (
            <CheckCircle2 className="w-4 h-4 text-[#D95D39] shrink-0" />
          )}
          <span>{statusMessage.text}</span>
        </motion.div>
      )}

      {/* Navigation Sub-Tabs with Framer Motion Pill */}
      <div className="flex space-x-2 border-b border-stone-200 pb-2 overflow-x-auto">
        {[
          { id: 'attendance', label: isHOD ? '1. Subject Attendance (View)' : '1. Subject Attendance & Overview', icon: Users },
          { id: 'marks', label: isHOD ? '2. CIE Marks Overview (View)' : '2. CIE Marks Entry (20 Marks Pattern)', icon: Award },
          { id: 'mentors', label: '3. Student Mentor List (69 Students)', icon: ShieldCheck },
          { id: 'notes', label: isHOD ? '4. Notes & Materials (View)' : '4. Upload Notes & Material', icon: FileUp },
          { id: 'announcements', label: isHOD ? '5. Department Notices (View)' : '5. Post Announcements', icon: Bell },
          { id: 'feedback', label: isHOD ? '6. Student Feedback (All 11 Faculty)' : '6. Student Feedback (My Reviews)', icon: MessageSquare }
        ].map((tab) => {
          const Icon = tab.icon;
          const isActive = activeSection === tab.id;
          return (
            <button
              key={tab.id}
              onClick={() => setActiveSection(tab.id)}
              className={`relative px-4 py-2.5 rounded-xl text-xs font-semibold whitespace-nowrap transition-colors flex items-center space-x-2 ${
                isActive ? 'text-white' : 'text-[#4B5563] hover:text-[#111827] hover:bg-[#F4EFEA]'
              }`}
            >
              {isActive && (
                <motion.div
                  layoutId="facultySubTabIndicator"
                  className="absolute inset-0 bg-[#D95D39] rounded-xl shadow-xs"
                  transition={{ type: "spring", stiffness: 380, damping: 30 }}
                />
              )}
              <span className="relative z-10 flex items-center space-x-2">
                <Icon className={`w-3.5 h-3.5 ${isActive ? 'text-white' : 'text-[#4B5563]'}`} />
                <span>{tab.label}</span>
              </span>
            </button>
          );
        })}
      </div>

      {/* ============================================================ */}
      {/* 1. ATTENDANCE MANAGEMENT & REGISTER CONSOLE */}
      {/* ============================================================ */}
      {activeSection === 'attendance' && (
        <motion.div 
          initial={{ opacity: 0, y: 12 }}
          animate={{ opacity: 1, y: 0 }}
          className="bg-white rounded-3xl p-6 sm:p-8 card-elevation border border-stone-200 space-y-6"
        >
          {/* Header & View Mode Switcher */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-stone-100 pb-5">
            <div>
              <div className="flex items-center space-x-2">
                <h3 className="text-base font-bold text-[#111827] tracking-tight">
                  Subject Attendance Management & Register
                </h3>
                <span className="text-[11px] font-bold px-2.5 py-0.5 rounded-full bg-[#F4EFEA] text-[#111827] border border-stone-200">
                  {students.length} Enrolled Students
                </span>
              </div>
              <p className="text-xs text-[#4B5563] mt-0.5">
                {selectedCourse.includes('22UISE521') 
                  ? 'Advanced Data Structures (ADS): Cohort filtered strictly to enrolled ADS students (Arti Mam).'
                  : selectedCourse.includes('22UISE522')
                  ? 'Human-Computer Interaction (HCI): Cohort filtered strictly to enrolled HCI students (Varsha Mam).'
                  : 'Core 5th Semester Subject: Access granted across all Section A registered students.'}
              </p>
            </div>

            {/* Sub-View Switcher: Overview vs Daily Session Marking */}
            <div className="flex items-center space-x-2 bg-[#F8F9FA] p-1.5 rounded-2xl border border-stone-200">
              <button
                type="button"
                onClick={() => setAttendanceViewMode('overview')}
                className={`px-3.5 py-2 rounded-xl text-xs font-bold transition-all flex items-center space-x-2 ${
                  attendanceViewMode === 'overview' || isHOD
                    ? 'bg-[#D95D39] text-white shadow-xs'
                    : 'text-[#4B5563] hover:text-[#111827]'
                }`}
              >
                <SlidersHorizontal className="w-3.5 h-3.5" />
                <span>Student Register & Smart Filters</span>
              </button>
              {!isHOD && (
                <button
                  type="button"
                  onClick={() => setAttendanceViewMode('mark')}
                  className={`px-3.5 py-2 rounded-xl text-xs font-bold transition-all flex items-center space-x-2 ${
                    attendanceViewMode === 'mark'
                      ? 'bg-[#D95D39] text-white shadow-xs'
                      : 'text-[#4B5563] hover:text-[#111827]'
                  }`}
                >
                  <CheckSquare className="w-3.5 h-3.5" />
                  <span>Take Daily Attendance</span>
                </button>
              )}
            </div>
          </div>

          {/* Assigned Course Selector (Universal across both sub-views) */}
          <div className="bg-[#F8F9FA] p-4 rounded-2xl border border-stone-200 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
            <div className="flex items-center space-x-3">
              <div className="w-8 h-8 rounded-xl bg-white border border-stone-200 flex items-center justify-center shrink-0">
                <BookOpen className="w-4 h-4 text-[#D95D39]" />
              </div>
              <div>
                <label className="block text-[11px] font-bold uppercase tracking-wider text-[#4B5563]">Current Course Selection</label>
                <div className="flex items-center flex-wrap gap-2 mt-0.5">
                  <span className="text-xs font-bold text-[#111827]">{selectedCourse} — {getCourseName(selectedCourse)}</span>
                  <span className="font-mono text-[10px] font-bold bg-[#F4EFEA] border border-[#EADBCE] text-[#D95D39] px-2 py-0.5 rounded-md">
                    {getCourseCredits(selectedCourse)} Credits • {getTotalClassesForCourse(selectedCourse)} Max Classes
                  </span>
                </div>
              </div>
            </div>

            <div className="w-full sm:w-80">
              <select
                value={selectedCourse}
                onChange={(e) => setSelectedCourse(e.target.value)}
                className="w-full px-3 py-2 rounded-xl border border-stone-200 text-xs font-semibold text-[#111827] focus:outline-none focus:ring-2 focus:ring-[#D95D39]/20 focus:border-[#D95D39] bg-white shadow-2xs"
              >
                {permittedCourses.map(c => (
                  <option key={c.code} value={c.code}>{c.code} - {c.name}</option>
                ))}
              </select>
            </div>
          </div>

          {/* SUB-VIEW A: STUDENT ATTENDANCE OVERVIEW + SMART FILTERS */}
          {(attendanceViewMode === 'overview' || isHOD) && (() => {
            const totalConducted = attendanceOverview?.totalSessionsConducted || getTotalClassesForCourse(selectedCourse);
            const courseCredits = attendanceOverview?.credits || getCourseCredits(selectedCourse);

            const overviewList = attendanceOverview?.students || students.map((s) => {
              const str = `${s.usn}_${selectedCourse}`;
              let hash = 0;
              for (let i = 0; i < str.length; i++) {
                hash = ((hash << 5) - hash) + str.charCodeAt(i);
                hash |= 0;
              }
              const absHash = Math.abs(hash);
              let pct;
              const bucket = absHash % 100;
              if (bucket < 8) pct = 25 + (absHash % 24);
              else if (bucket < 22) pct = 60 + (absHash % 15);
              else if (bucket < 60) pct = 75 + (absHash % 14);
              else pct = 89 + (absHash % 10);
              if (pct > 100) pct = 100;

              const attended = Math.max(1, Math.min(totalConducted, Math.round((pct / 100) * totalConducted)));
              const actualPct = Math.round(((attended / totalConducted) * 100) * 10) / 10;
              return {
                usn: s.usn,
                fullName: s.fullName || s.name,
                attended,
                conducted: totalConducted,
                totalClasses: totalConducted,
                credits: courseCredits,
                percentage: actualPct,
                status: actualPct >= 75 ? 'Satisfactory' : (actualPct >= 60 ? 'Eligible with Fine' : 'Critical Shortage'),
                mentorName: s.mentorName || s.mentor,
                elective: s.electiveCourse || s.elective
              };
            });

            // Live smart filtering
            const filteredOverview = overviewList.filter(st => {
              const matchesSearch = !overviewSearch.trim() || 
                st.usn.toLowerCase().includes(overviewSearch.toLowerCase().trim()) ||
                st.fullName.toLowerCase().includes(overviewSearch.toLowerCase().trim());

              if (!matchesSearch) return false;

              const pct = Number(st.percentage) || 0;
              const threshold = Number(overviewThreshold) || 0;

              if (overviewCondition === '<') {
                return pct < threshold;
              } else if (overviewCondition === '>') {
                return pct > threshold;
              }
              return true; // 'all'
            });

            const avgPct = attendanceOverview?.averageAttendancePercentage || (
              overviewList.length 
                ? Math.round((overviewList.reduce((acc, cur) => acc + (cur.percentage || 0), 0) / overviewList.length) * 10) / 10 
                : 81.4
            );
            const shortageCount = overviewList.filter(s => (s.percentage || 0) < 75).length;
            const criticalCount = overviewList.filter(s => (s.percentage || 0) < 60).length;

            return (
              <div className="space-y-5 animate-fade-in">
                {/* Metrics Cards Bar */}
                <div className="grid grid-cols-2 sm:grid-cols-4 gap-3">
                  <div className="p-4 rounded-2xl bg-[#F8F9FA] border border-stone-200">
                    <span className="text-[11px] font-semibold text-[#4B5563] block">Total Enrolled</span>
                    <span className="text-xl font-extrabold text-[#111827] mt-0.5 block">{overviewList.length}</span>
                    <span className="text-[10px] text-stone-400">Class Cohort</span>
                  </div>

                  <div className="p-4 rounded-2xl bg-[#F8F9FA] border border-stone-200">
                    <span className="text-[11px] font-semibold text-[#4B5563] block">Sessions Conducted</span>
                    <span className="text-xl font-extrabold text-[#111827] mt-0.5 block">{totalConducted}</span>
                    <span className="text-[10px] text-stone-400 font-semibold">{courseCredits} Credits ({totalConducted} Max Classes)</span>
                  </div>

                  <div className="p-4 rounded-2xl bg-[#F8F9FA] border border-stone-200">
                    <span className="text-[11px] font-semibold text-[#4B5563] block">Average Attendance</span>
                    <span className="text-xl font-extrabold text-[#111827] mt-0.5 block">{avgPct}%</span>
                    <span className="text-[10px] text-stone-400">Course Median</span>
                  </div>

                  <div className="p-4 rounded-2xl bg-[#F4EFEA] border border-[#EADBCE]">
                    <span className="text-[11px] font-semibold text-[#C84B28] block">Shortage (&lt; 75%)</span>
                    <span className="text-xl font-extrabold text-[#D95D39] mt-0.5 block">{shortageCount} Students</span>
                    <span className="text-[10px] text-[#4B5563]">{criticalCount} Critical (&lt;60%)</span>
                  </div>
                </div>

                {/* Smart Filter & Search Controls */}
                <div className="p-4 rounded-2xl bg-[#F8F9FA] border border-stone-200 space-y-3">
                  <div className="grid grid-cols-1 sm:grid-cols-12 gap-3 items-center">
                    {/* Live Search Bar */}
                    <div className="sm:col-span-6 relative">
                      <Search className="w-4 h-4 text-stone-400 absolute left-3.5 top-1/2 -translate-y-1/2" />
                      <input
                        type="text"
                        value={overviewSearch}
                        onChange={(e) => setOverviewSearch(e.target.value)}
                        placeholder="Search student by name or USN (e.g. 2SD24IS001 or Amit)..."
                        className="w-full pl-10 pr-4 py-2.5 rounded-xl border border-stone-200 text-xs text-[#111827] focus:outline-none focus:ring-2 focus:ring-[#D95D39]/20 focus:border-[#D95D39] bg-white shadow-2xs"
                      />
                      {overviewSearch && (
                        <button
                          type="button"
                          onClick={() => setOverviewSearch('')}
                          className="absolute right-3 top-1/2 -translate-y-1/2 text-stone-400 hover:text-[#111827]"
                        >
                          <X className="w-3.5 h-3.5" />
                        </button>
                      )}
                    </div>

                    {/* Condition Filter (< or >) */}
                    <div className="sm:col-span-3">
                      <select
                        value={overviewCondition}
                        onChange={(e) => setOverviewCondition(e.target.value)}
                        className="w-full px-3 py-2.5 rounded-xl border border-stone-200 text-xs font-semibold text-[#111827] focus:outline-none focus:ring-2 focus:ring-[#D95D39]/20 focus:border-[#D95D39] bg-white shadow-2xs"
                      >
                        <option value="all">All Attendance Levels</option>
                        <option value="<">Less than (&lt;)</option>
                        <option value=">">Greater than (&gt;)</option>
                      </select>
                    </div>

                    {/* Threshold Percentage Input */}
                    <div className="sm:col-span-3 flex items-center space-x-2">
                      <div className="relative flex-1">
                        <input
                          type="number"
                          min="0"
                          max="100"
                          value={overviewThreshold}
                          onChange={(e) => setOverviewThreshold(Number(e.target.value))}
                          disabled={overviewCondition === 'all'}
                          className={`w-full px-3 py-2.5 rounded-xl border text-xs font-mono font-bold focus:outline-none focus:ring-2 focus:ring-[#D95D39]/20 focus:border-[#D95D39] bg-white shadow-2xs ${
                            overviewCondition === 'all' ? 'opacity-50 cursor-not-allowed border-stone-200 text-stone-400' : 'border-stone-200 text-[#111827]'
                          }`}
                        />
                        <span className="absolute right-3 top-1/2 -translate-y-1/2 text-xs font-bold text-stone-400">%</span>
                      </div>
                      <button
                        type="button"
                        onClick={() => {
                          setOverviewSearch('');
                          setOverviewCondition('all');
                          setOverviewThreshold(75);
                        }}
                        className="p-2.5 rounded-xl border border-stone-200 bg-white hover:bg-stone-50 text-[#4B5563] shadow-2xs"
                        title="Reset Filters"
                      >
                        <RefreshCw className="w-3.5 h-3.5" />
                      </button>
                    </div>
                  </div>

                  {/* Preset Filter Chips + Excel Attendance Export */}
                  <div className="flex flex-wrap items-center justify-between gap-2 pt-1 border-t border-stone-200/60">
                    <div className="flex flex-wrap items-center gap-2">
                      <span className="text-[11px] font-bold text-[#4B5563] mr-1">Quick Presets:</span>
                      <button
                        type="button"
                        onClick={() => { setOverviewCondition('all'); }}
                        className={`px-3 py-1 rounded-lg text-xs font-semibold transition-all ${
                          overviewCondition === 'all'
                            ? 'bg-[#111827] text-white shadow-2xs'
                            : 'bg-white text-[#4B5563] border border-stone-200 hover:bg-stone-100'
                        }`}
                      >
                        All ({overviewList.length})
                      </button>
                      <button
                        type="button"
                        onClick={() => { setOverviewCondition('<'); setOverviewThreshold(75); }}
                        className={`px-3 py-1 rounded-lg text-xs font-semibold transition-all ${
                          overviewCondition === '<' && overviewThreshold === 75
                            ? 'bg-[#D95D39] text-white shadow-2xs'
                            : 'bg-white text-[#C84B28] border border-[#EADBCE] hover:bg-[#F4EFEA]'
                        }`}
                      >
                        Shortage &lt; 75% ({shortageCount})
                      </button>
                      <button
                        type="button"
                        onClick={() => { setOverviewCondition('<'); setOverviewThreshold(60); }}
                        className={`px-3 py-1 rounded-lg text-xs font-semibold transition-all ${
                          overviewCondition === '<' && overviewThreshold === 60
                            ? 'bg-[#D95D39] text-white shadow-2xs'
                            : 'bg-white text-[#C84B28] border border-[#EADBCE] hover:bg-[#F4EFEA]'
                        }`}
                      >
                        Critical Shortage &lt; 60% ({criticalCount})
                      </button>
                      <button
                        type="button"
                        onClick={() => { setOverviewCondition('>'); setOverviewThreshold(85); }}
                        className={`px-3 py-1 rounded-lg text-xs font-semibold transition-all ${
                          overviewCondition === '>' && overviewThreshold === 85
                            ? 'bg-[#111827] text-white shadow-2xs'
                            : 'bg-white text-[#4B5563] border border-stone-200 hover:bg-stone-100'
                        }`}
                      >
                        High Attendance &gt; 85%
                      </button>
                    </div>
                    <button
                      type="button"
                      onClick={() => handleDownloadAttendanceXls(selectedCourse, courseCredits, totalConducted, avgPct, overviewList)}
                      className="cursor-pointer bg-[#D95D39] hover:bg-[#C84B28] text-white text-xs font-semibold px-3.5 py-1.5 rounded-xl flex items-center space-x-1.5 transition-colors shadow-2xs"
                    >
                      <Download className="w-3.5 h-3.5 text-white" />
                      <span>Download Attendance (.xls)</span>
                    </button>
                  </div>
                </div>

                {/* Summary Table */}
                <div className="border border-stone-200 rounded-2xl overflow-hidden divide-y divide-stone-100 shadow-2xs">
                  <div className="bg-[#F8F9FA] px-5 py-3 text-xs font-bold text-[#4B5563] grid grid-cols-12 sticky top-0 z-10">
                    <span className="col-span-1">#</span>
                    <span className="col-span-3">USN</span>
                    <span className="col-span-3">Student Name</span>
                    <span className="col-span-2 text-center">Classes Attended / Total</span>
                    <span className="col-span-1 text-center">Attendance %</span>
                    <span className="col-span-2 text-right">Eligibility Status</span>
                  </div>

                  <div className="max-h-[500px] overflow-y-auto divide-y divide-stone-100">
                    {filteredOverview.length > 0 ? (
                      filteredOverview.map((st, idx) => {
                        const pct = Number(st.percentage) || 0;
                        const isShortage = pct < 75;
                        const isCritical = pct < 60;
                        return (
                          <div 
                            key={st.usn} 
                            className={`px-5 py-3 text-xs grid grid-cols-12 items-center transition-colors ${
                              isCritical ? 'bg-[#FFF9F7] hover:bg-[#FCEEEA]' : 'hover:bg-[#F8F9FA]'
                            }`}
                          >
                            <span className="col-span-1 text-stone-400 font-mono text-[11px]">{idx + 1}</span>
                            <div className="col-span-3">
                              <span className="font-mono font-bold text-[#111827] block">{st.usn}</span>
                              <span className="text-[10px] text-[#4B5563] block">Mentor: {st.mentorName || 'Faculty Mentor'}</span>
                            </div>
                            <div className="col-span-3">
                              <span className="font-semibold text-[#111827] block">{st.fullName || st.name}</span>
                              <span className="text-[10px] font-bold px-1.5 py-0.2 rounded bg-[#F4EFEA] text-[#111827] border border-stone-200 inline-block mt-0.5">
                                {st.elective || (st.usn in {'2SD24IS003':1} ? 'ADS' : 'HCI')}
                              </span>
                            </div>
                            <div className="col-span-2 text-center">
                              <span className="font-mono font-bold text-sm text-[#111827]">
                                {st.attended} <span className="text-stone-400 text-xs font-normal">/ {st.conducted}</span>
                              </span>
                            </div>
                            <div className="col-span-1 text-center">
                              <span className={`font-mono font-bold text-xs px-2.5 py-1 rounded-lg inline-block ${
                                isCritical
                                  ? 'bg-[#D95D39] text-white shadow-2xs'
                                  : isShortage
                                  ? 'bg-[#F4EFEA] text-[#C84B28] border border-[#EADBCE]'
                                  : 'bg-[#F4EFEA] text-[#111827] border border-stone-200'
                              }`}>
                                {pct.toFixed(1)}%
                              </span>
                            </div>
                            <div className="col-span-2 text-right">
                              <span className={`text-[11px] font-bold px-2.5 py-1 rounded-full inline-block ${
                                isCritical
                                  ? 'bg-stone-900 text-white'
                                  : isShortage
                                  ? 'bg-[#F4EFEA] text-[#C84B28] border border-[#EADBCE]'
                                  : 'bg-stone-100 text-[#111827] border border-stone-200'
                              }`}>
                                {st.status || (pct >= 75 ? 'Satisfactory' : (pct >= 60 ? 'Eligible with Fine' : 'Critical Shortage'))}
                              </span>
                            </div>
                          </div>
                        );
                      })
                    ) : (
                      <div className="py-12 text-center text-[#4B5563] space-y-2">
                        <Filter className="w-8 h-8 text-stone-300 mx-auto" />
                        <p className="text-xs font-bold text-[#111827]">No Students Match Current Criteria</p>
                        <p className="text-[11px] text-stone-400">
                          No enrolled students found matching condition: <strong>{overviewCondition} {overviewThreshold}%</strong> {overviewSearch && `and search "${overviewSearch}"`}.
                        </p>
                        <button
                          type="button"
                          onClick={() => {
                            setOverviewSearch('');
                            setOverviewCondition('all');
                            setOverviewThreshold(75);
                          }}
                          className="px-3.5 py-1.5 rounded-xl text-xs font-semibold bg-[#F4EFEA] text-[#111827] border border-stone-200 hover:bg-[#EADBCE] mt-2"
                        >
                          Reset Filters
                        </button>
                      </div>
                    )}
                  </div>
                </div>
              </div>
            );
          })()}

          {/* SUB-VIEW B: TAKE DAILY ATTENDANCE SESSION */}
          {!isHOD && attendanceViewMode === 'mark' && (
            <form onSubmit={handleAttendanceSubmit} className="space-y-6 animate-fade-in">
              <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 bg-[#F8F9FA] p-4 rounded-2xl border border-stone-200">
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 flex-1">
                  <div>
                    <label className="block text-xs font-semibold text-[#111827] mb-1.5">Session Date</label>
                    <input
                      type="date"
                      value={sessionDate}
                      onChange={(e) => setSessionDate(e.target.value)}
                      className="w-full px-3 py-2 rounded-xl border border-stone-200 text-xs text-[#111827] focus:outline-none focus:ring-2 focus:ring-[#D95D39]/20 focus:border-[#D95D39] bg-white shadow-2xs"
                    />
                  </div>

                  <div>
                    <label className="block text-xs font-semibold text-[#111827] mb-1.5">Hour / Period</label>
                    <select
                      value={hourPeriod}
                      onChange={(e) => setHourPeriod(e.target.value)}
                      className="w-full px-3 py-2 rounded-xl border border-stone-200 text-xs text-[#111827] focus:outline-none focus:ring-2 focus:ring-[#D95D39]/20 focus:border-[#D95D39] bg-white shadow-2xs"
                    >
                      <option>Hour 1 (09:00 - 10:00 AM)</option>
                      <option>Hour 2 (10:00 - 11:00 AM)</option>
                      <option>Hour 3 (11:15 - 12:15 PM)</option>
                      <option>Hour 4 (12:15 - 01:15 PM)</option>
                      <option>Hour 5 (02:00 - 03:00 PM)</option>
                      <option>Hour 6 (03:00 - 04:00 PM)</option>
                    </select>
                  </div>
                </div>

                <div className="flex items-center space-x-2 self-end sm:self-center pt-2 sm:pt-0">
                  <motion.button
                    whileHover={{ scale: 1.02 }}
                    whileTap={{ scale: 0.98 }}
                    type="button"
                    onClick={() => toggleAllAttendance(true)}
                    className="px-3.5 py-2 rounded-xl text-xs font-semibold bg-[#F4EFEA] text-[#111827] border border-stone-200 hover:bg-[#EADBCE] transition-colors shadow-2xs"
                  >
                    Mark All Present
                  </motion.button>
                  <motion.button
                    whileHover={{ scale: 1.02 }}
                    whileTap={{ scale: 0.98 }}
                    type="button"
                    onClick={() => toggleAllAttendance(false)}
                    className="px-3.5 py-2 rounded-xl text-xs font-semibold bg-stone-100 text-[#4B5563] border border-stone-200 hover:bg-stone-200 transition-colors shadow-2xs"
                  >
                    Mark All Absent
                  </motion.button>
                </div>
              </div>

              {/* Students Roster Grid */}
              <div className="border border-stone-200 rounded-2xl overflow-hidden divide-y divide-stone-100 max-h-[500px] overflow-y-auto shadow-2xs">
                <div className="bg-[#F8F9FA] px-5 py-3 text-xs font-bold text-[#4B5563] grid grid-cols-12 sticky top-0 z-10 shadow-2xs">
                  <span className="col-span-1">#</span>
                  <span className="col-span-3">USN</span>
                  <span className="col-span-4">Student Full Name</span>
                  <span className="col-span-2">Track Code</span>
                  <span className="col-span-2 text-right">Attendance Action</span>
                </div>

                {students.map((st, idx) => {
                  const isPres = attendanceState[st.usn] ?? true;
                  const el = st.electiveCourse || st.elective || (st.usn in {'2SD24IS003':1} ? 'ADS' : 'HCI');
                  return (
                    <div key={st.usn} className="px-5 py-2.5 text-xs grid grid-cols-12 items-center hover:bg-[#F8F9FA] transition-colors">
                      <span className="col-span-1 text-stone-400 font-mono">{idx + 1}</span>
                      <span className="col-span-3 font-mono font-bold text-[#111827]">{st.usn}</span>
                      <span className="col-span-4 font-semibold text-[#111827]">{st.fullName || st.name}</span>
                      <span className="col-span-2">
                        <span className="text-[10px] font-bold px-2 py-0.5 rounded-full bg-[#F4EFEA] text-[#111827] border border-stone-200">
                          {el}
                        </span>
                      </span>
                      <div className="col-span-2 flex justify-end">
                        <motion.button
                          whileTap={{ scale: 0.95 }}
                          type="button"
                          onClick={() => setAttendanceState({ ...attendanceState, [st.usn]: !isPres })}
                          className={`px-3 py-1.5 rounded-xl text-xs font-bold transition-all flex items-center space-x-1.5 ${
                            isPres
                              ? 'bg-[#D95D39] text-white shadow-2xs'
                              : 'bg-stone-700 text-stone-200 shadow-2xs'
                          }`}
                        >
                          {isPres ? <Check className="w-3.5 h-3.5" /> : <X className="w-3.5 h-3.5" />}
                          <span>{isPres ? 'Present' : 'Absent'}</span>
                        </motion.button>
                      </div>
                    </div>
                  );
                })}
              </div>

              <div className="flex justify-end pt-2">
                <motion.button
                  whileHover={{ scale: 1.02 }}
                  whileTap={{ scale: 0.98 }}
                  type="submit"
                  disabled={submittingAttendance}
                  className="bg-[#D95D39] hover:bg-[#C84B28] text-white font-semibold text-xs px-6 py-3 rounded-xl transition-all shadow-sm flex items-center space-x-2 disabled:opacity-60"
                >
                  <Save className="w-4 h-4 text-white" />
                  <span>{submittingAttendance ? 'Saving Attendance...' : 'Submit & Lock Attendance Record'}</span>
                </motion.button>
              </div>
            </form>
          )}
        </motion.div>
      )}

      {/* ============================================================ */}
      {/* 2. CIE MARKS ENTRY CONSOLE (20 MARKS PATTERN) */}
      {/* ============================================================ */}
      {activeSection === 'marks' && (
        <motion.div 
          initial={{ opacity: 0, y: 12 }}
          animate={{ opacity: 1, y: 0 }}
          className="bg-white rounded-3xl p-6 sm:p-8 card-elevation border border-stone-200 space-y-6"
        >
          <div className="border-b border-stone-100 pb-5">
            <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
              <div>
                <h3 className="text-base font-bold text-[#111827] tracking-tight">
                  {isHOD ? 'Continuous Internal Evaluation (CIE) Marks Overview (Read-Only)' : 'Continuous Internal Evaluation (CIE) Marks Entry'}
                </h3>
                <p className="text-xs text-[#4B5563] mt-0.5">
                  {isOneCreditMarksCourse ? (
                    <>1-Credit Course / Lab pattern: <strong>20 direct questions / direct IA score (out of 20)</strong> — no Q1a/Q1b sub-question split.</>
                  ) : (
                    <>Question-wise evaluation pattern: <strong>Q1 Choice (1a+1b)</strong> or <strong>Q2 Choice (2a+2b)</strong> + <strong>Q3 Compulsory (3a+3b)</strong> = <strong>Max 20 Marks</strong></>
                  )}
                </p>
              </div>
              <div className="flex flex-wrap items-center gap-2 self-start sm:self-auto">
                <span className="text-xs font-semibold px-3 py-1.5 rounded-xl bg-[#F4EFEA] text-[#111827] border border-stone-200">
                  Strict Integer Round-Off (No Decimals)
                </span>
                <button
                  type="button"
                  onClick={handleDownloadMarksXls}
                  className="cursor-pointer bg-[#D95D39] hover:bg-[#C84B28] text-white text-xs font-semibold px-3.5 py-1.5 rounded-xl flex items-center space-x-1.5 transition-colors shadow-2xs"
                >
                  <Download className="w-3.5 h-3.5 text-white" />
                  <span>Download Marks (.xls)</span>
                </button>
              </div>
            </div>

            {isHOD && (
              <div className="mt-3 p-3.5 rounded-xl bg-[#F4EFEA] border border-[#EADBCE] text-xs text-[#111827] flex items-center justify-between gap-2">
                <span>
                  <strong className="text-[#C84B28]">HOD Read-Only Audit Mode:</strong> You can inspect IA-1, IA-2, IA-3, CTA, and Total CIE marks across all department courses and export them to Excel. Editing or locking student marks is restricted to assigned faculty.
                </span>
              </div>
            )}

            {/* Question Paper Pattern Rule Explanatory Card */}
            <div className="mt-4 p-4 rounded-2xl bg-[#F8F9FA] border border-stone-200 text-xs space-y-2">
              <div className="flex items-center space-x-2 font-bold text-[#111827]">
                <Sparkles className="w-4 h-4 text-[#D95D39]" />
                <span>
                  {isOneCreditMarksCourse
                    ? '1-Credit Course (ES / Lab) Direct Evaluation Formula (Max 20 Marks per IA)'
                    : 'SDMCET College Question Paper Evaluation Formula (Max 20 Marks)'}
                </span>
              </div>
              {isOneCreditMarksCourse ? (
                <div className="grid grid-cols-1 md:grid-cols-3 gap-3 pt-1 text-[11px] text-[#4B5563]">
                  <div className="p-2.5 rounded-xl bg-white border border-stone-200">
                    <span className="font-bold text-[#111827] block mb-0.5">1. Direct 20-Mark IA (Max 20)</span>
                    20 total questions / direct assessment.<br />
                    Enter single integer score out of <strong>20</strong> (no Q1a/Q1b split).
                  </div>
                  <div className="p-2.5 rounded-xl bg-white border border-stone-200">
                    <span className="font-bold text-[#111827] block mb-0.5">2. CTA Component (Max 10)</span>
                    Lab records / assignments / quizzes.<br />
                    Evaluated separately out of <strong>10 Marks</strong>.
                  </div>
                  <div className="p-2.5 rounded-xl bg-white border border-stone-200">
                    <span className="font-bold text-[#111827] block mb-0.5">3. Final CIE Calculation (Max 50)</span>
                    Best 2 of 3 IAs (40) + CTA (10) = <strong>50 Marks Total</strong>
                  </div>
                </div>
              ) : (
                <div className="grid grid-cols-1 md:grid-cols-3 gap-3 pt-1 text-[11px] text-[#4B5563]">
                  <div className="p-2.5 rounded-xl bg-white border border-stone-200">
                    <span className="font-bold text-[#111827] block mb-0.5">1. Choice Questions (Max 10)</span>
                    Q1: 1a (5) + 1b (5) = Q1 Total<br />
                    Q2: 2a (5) + 2b (5) = Q2 Total<br />
                    <strong>Best Choice = Math.max(Q1, Q2)</strong>
                  </div>
                  <div className="p-2.5 rounded-xl bg-white border border-stone-200">
                    <span className="font-bold text-[#111827] block mb-0.5">2. Compulsory Question (Max 10)</span>
                    Q3: 3a (5) + 3b (5) = Q3 Total<br />
                    Mandatory module question for all students.
                  </div>
                  <div className="p-2.5 rounded-xl bg-white border border-stone-200">
                    <span className="font-bold text-[#111827] block mb-0.5">3. Final CIE Calculation (Max 50)</span>
                    IA Total = Best Choice + Q3 = <strong>20 Marks</strong><br />
                    Best 2 of 3 IAs (40) + CTA (10) = <strong>50 Marks Total</strong>
                  </div>
                </div>
              )}
            </div>
          </div>

          <form onSubmit={handleMarksSubmit} className="space-y-6">
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <div>
                <label className="block text-xs font-semibold text-[#111827] mb-1.5">Select Course</label>
                <select
                  value={marksCourse}
                  onChange={(e) => setMarksCourse(e.target.value)}
                  className="w-full px-3 py-2 rounded-xl border border-stone-200 text-xs text-[#111827] focus:outline-none focus:ring-2 focus:ring-[#D95D39]/20 focus:border-[#D95D39] bg-white shadow-2xs"
                >
                  {permittedCourses.map(c => (
                    <option key={c.code} value={c.code}>{c.code} - {c.name}</option>
                  ))}
                </select>
              </div>

              <div>
                <label className="block text-xs font-semibold text-[#111827] mb-1.5">Assessment Component</label>
                <select
                  value={assessmentType}
                  onChange={(e) => setAssessmentType(e.target.value)}
                  className="w-full px-3 py-2 rounded-xl border border-stone-200 text-xs text-[#111827] focus:outline-none focus:ring-2 focus:ring-[#D95D39]/20 focus:border-[#D95D39] bg-white shadow-2xs"
                >
                  <option value="IA1">Internal Assessment 1 (IA-1, {isOneCreditMarksCourse ? 'Direct 20 Marks' : 'Question-Wise'}, Max: 20)</option>
                  <option value="IA2">Internal Assessment 2 (IA-2, {isOneCreditMarksCourse ? 'Direct 20 Marks' : 'Question-Wise'}, Max: 20)</option>
                  <option value="IA3">Internal Assessment 3 (IA-3, {isOneCreditMarksCourse ? 'Direct 20 Marks' : 'Question-Wise'}, Max: 20)</option>
                  <option value="CTA">Course Total Assessment (CTA, Max: 10 Marks)</option>
                </select>
              </div>
            </div>

            {/* MARKS ENTRY TABLE: DIRECT /20 FOR 1-CREDIT COURSES vs QUESTION-WISE FOR 2-4 CREDIT COURSES */}
            <fieldset disabled={isHOD} className="border-0 p-0 m-0 min-w-0 [&_input:disabled]:bg-stone-100 [&_input:disabled]:text-stone-500 [&_input:disabled]:cursor-not-allowed">
            {assessmentType !== 'CTA' && isOneCreditMarksCourse ? (
              <div className="border border-stone-200 rounded-2xl overflow-hidden divide-y divide-stone-100 max-h-[550px] overflow-y-auto shadow-2xs">
                <div className="bg-[#F8F9FA] px-5 py-3 text-xs font-bold text-[#4B5563] grid grid-cols-12 sticky top-0 z-10 shadow-2xs items-center">
                  <span className="col-span-1">#</span>
                  <span className="col-span-3">USN</span>
                  <span className="col-span-5">Student Name</span>
                  <span className="col-span-3 text-right">{assessmentType} Score (Max: 20 Marks)</span>
                </div>

                {(marksStudents.length > 0 ? marksStudents : students).map((st, idx) => {
                  const u = (st.usn || '').trim().toUpperCase();
                  const val = marksState[u] ?? 0;
                  return (
                    <div key={st.usn} className="px-5 py-3 text-xs grid grid-cols-12 items-center hover:bg-[#F8F9FA] transition-colors">
                      <span className="col-span-1 text-stone-400 font-mono">{idx + 1}</span>
                      <span className="col-span-3 font-mono font-bold text-[#111827]">{st.usn}</span>
                      <span className="col-span-5 font-semibold text-[#111827]">{st.fullName || st.name}</span>
                      <div className="col-span-3 flex justify-end items-center space-x-2">
                        <input
                          type="number"
                          step="1"
                          min="0"
                          max="20"
                          value={val}
                          onChange={(e) => {
                            const num = Math.min(20, Math.max(0, Math.round(Number(e.target.value) || 0)));
                            setDirtyMarksUsns(prev => {
                              const next = new Set(prev);
                              next.add(u);
                              return next;
                            });
                            setMarksState(prev => ({ ...prev, [u]: num }));
                          }}
                          className="w-20 px-3 py-1.5 rounded-lg border border-stone-200 text-xs text-right font-mono font-bold text-[#111827] focus:outline-none focus:ring-2 focus:ring-[#D95D39]/20 focus:border-[#D95D39] bg-white"
                        />
                        <span className="text-xs font-bold text-stone-400">/ 20</span>
                      </div>
                    </div>
                  );
                })}
              </div>
            ) : assessmentType !== 'CTA' ? (
              <div className="border border-stone-200 rounded-2xl overflow-hidden divide-y divide-stone-100 max-h-[550px] overflow-y-auto shadow-2xs">
                <div className="bg-[#F8F9FA] px-4 py-3 text-xs font-bold text-[#4B5563] grid grid-cols-12 sticky top-0 z-10 shadow-2xs text-center items-center">
                  <span className="col-span-1 text-left">#</span>
                  <span className="col-span-3 text-left">Student Details</span>
                  <span className="col-span-2">Q1 Choice (1a+1b)</span>
                  <span className="col-span-2">Q2 Choice (2a+2b)</span>
                  <span className="col-span-1">Best Choice</span>
                  <span className="col-span-2">Q3 Compulsory</span>
                  <span className="col-span-1 text-right">IA Total</span>
                </div>

                {(marksStudents.length > 0 ? marksStudents : students).map((st, idx) => {
                  const u = (st.usn || '').trim().toUpperCase();
                  const sub = subMarksState[u] || { q1a: 0, q1b: 0, q2a: 0, q2b: 0, q3a: 0, q3b: 0 };
                  const s1a = Number(sub.q1a) || 0;
                  const s1b = Number(sub.q1b) || 0;
                  const s2a = Number(sub.q2a) || 0;
                  const s2b = Number(sub.q2b) || 0;
                  const s3a = Number(sub.q3a) || 0;
                  const s3b = Number(sub.q3b) || 0;

                  const q1Total = s1a + s1b;
                  const q2Total = s2a + s2b;
                  const bestChoice = Math.max(q1Total, q2Total);
                  const q3Total = s3a + s3b;
                  const iaTotal = bestChoice + q3Total;

                  const updateSubField = (field, val) => {
                    const intVal = Math.min(5, Math.max(0, Math.round(Number(val) || 0)));
                    setDirtyMarksUsns(prev => {
                      const next = new Set(prev);
                      next.add(u);
                      return next;
                    });
                    setSubMarksState(prev => ({
                      ...prev,
                      [u]: {
                        ...(prev[u] || { q1a: 0, q1b: 0, q2a: 0, q2b: 0, q3a: 0, q3b: 0 }),
                        [field]: intVal
                      }
                    }));
                  };

                  return (
                    <div key={st.usn} className="px-4 py-3 text-xs grid grid-cols-12 items-center hover:bg-[#F8F9FA] transition-colors text-center">
                      <span className="col-span-1 text-left text-stone-400 font-mono text-[11px]">{idx + 1}</span>
                      
                      <div className="col-span-3 text-left">
                        <span className="font-mono font-bold text-[#111827] block text-xs">{st.usn}</span>
                        <span className="text-[11px] text-[#4B5563] block truncate">{st.fullName || st.name}</span>
                      </div>

                      {/* Q1: 1a (5) + 1b (5) */}
                      <div className="col-span-2 flex items-center justify-center space-x-1.5">
                        <div className="flex flex-col items-center">
                          <span className="text-[9px] text-stone-400 font-semibold">1a</span>
                          <input
                            type="number"
                            min="0"
                            max="5"
                            step="1"
                            value={s1a}
                            onChange={(e) => updateSubField('q1a', e.target.value)}
                            className="w-10 px-1 py-1 rounded-lg border border-stone-200 text-xs text-center font-mono font-bold focus:outline-none focus:ring-1 focus:ring-[#D95D39] bg-white"
                          />
                        </div>
                        <span className="text-stone-300 font-bold mt-3">+</span>
                        <div className="flex flex-col items-center">
                          <span className="text-[9px] text-stone-400 font-semibold">1b</span>
                          <input
                            type="number"
                            min="0"
                            max="5"
                            step="1"
                            value={s1b}
                            onChange={(e) => updateSubField('q1b', e.target.value)}
                            className="w-10 px-1 py-1 rounded-lg border border-stone-200 text-xs text-center font-mono font-bold focus:outline-none focus:ring-1 focus:ring-[#D95D39] bg-white"
                          />
                        </div>
                        <span className="text-[10px] font-mono font-bold text-[#4B5563] ml-1 mt-3">
                          ={q1Total}
                        </span>
                      </div>

                      {/* Q2: 2a (5) + 2b (5) */}
                      <div className="col-span-2 flex items-center justify-center space-x-1.5">
                        <div className="flex flex-col items-center">
                          <span className="text-[9px] text-stone-400 font-semibold">2a</span>
                          <input
                            type="number"
                            min="0"
                            max="5"
                            step="1"
                            value={s2a}
                            onChange={(e) => updateSubField('q2a', e.target.value)}
                            className="w-10 px-1 py-1 rounded-lg border border-stone-200 text-xs text-center font-mono font-bold focus:outline-none focus:ring-1 focus:ring-[#D95D39] bg-white"
                          />
                        </div>
                        <span className="text-stone-300 font-bold mt-3">+</span>
                        <div className="flex flex-col items-center">
                          <span className="text-[9px] text-stone-400 font-semibold">2b</span>
                          <input
                            type="number"
                            min="0"
                            max="5"
                            step="1"
                            value={s2b}
                            onChange={(e) => updateSubField('q2b', e.target.value)}
                            className="w-10 px-1 py-1 rounded-lg border border-stone-200 text-xs text-center font-mono font-bold focus:outline-none focus:ring-1 focus:ring-[#D95D39] bg-white"
                          />
                        </div>
                        <span className="text-[10px] font-mono font-bold text-[#4B5563] ml-1 mt-3">
                          ={q2Total}
                        </span>
                      </div>

                      {/* Best Choice: Math.max(Q1, Q2) */}
                      <div className="col-span-1 flex justify-center">
                        <span className="font-mono font-bold text-xs px-2 py-1 rounded-lg bg-[#F4EFEA] text-[#111827] border border-stone-200" title={`Best of Q1 (${q1Total}) vs Q2 (${q2Total})`}>
                          {bestChoice}/10
                        </span>
                      </div>

                      {/* Q3: 3a (5) + 3b (5) */}
                      <div className="col-span-2 flex items-center justify-center space-x-1.5">
                        <div className="flex flex-col items-center">
                          <span className="text-[9px] text-stone-400 font-semibold">3a</span>
                          <input
                            type="number"
                            min="0"
                            max="5"
                            step="1"
                            value={s3a}
                            onChange={(e) => updateSubField('q3a', e.target.value)}
                            className="w-10 px-1 py-1 rounded-lg border border-stone-200 text-xs text-center font-mono font-bold focus:outline-none focus:ring-1 focus:ring-[#D95D39] bg-white"
                          />
                        </div>
                        <span className="text-stone-300 font-bold mt-3">+</span>
                        <div className="flex flex-col items-center">
                          <span className="text-[9px] text-stone-400 font-semibold">3b</span>
                          <input
                            type="number"
                            min="0"
                            max="5"
                            step="1"
                            value={s3b}
                            onChange={(e) => updateSubField('q3b', e.target.value)}
                            className="w-10 px-1 py-1 rounded-lg border border-stone-200 text-xs text-center font-mono font-bold focus:outline-none focus:ring-1 focus:ring-[#D95D39] bg-white"
                          />
                        </div>
                        <span className="text-[10px] font-mono font-bold text-[#4B5563] ml-1 mt-3">
                          ={q3Total}
                        </span>
                      </div>

                      {/* Auto IA Total: Best Choice + Q3 Total */}
                      <div className="col-span-1 flex justify-end">
                        <span className="bg-[#D95D39] text-white font-mono font-extrabold px-2.5 py-1 rounded-lg text-xs shadow-2xs">
                          {iaTotal}/20
                        </span>
                      </div>
                    </div>
                  );
                })}
              </div>
            ) : (
              /* CTA SCORE ENTRY (OUT OF 10) */
              <div className="border border-stone-200 rounded-2xl overflow-hidden divide-y divide-stone-100 max-h-[500px] overflow-y-auto shadow-2xs">
                <div className="bg-[#F8F9FA] px-5 py-3 text-xs font-bold text-[#4B5563] grid grid-cols-12 sticky top-0 z-10">
                  <span className="col-span-1">#</span>
                  <span className="col-span-3">USN</span>
                  <span className="col-span-5">Student Name</span>
                  <span className="col-span-3 text-right">CTA Score (Max: 10 Marks)</span>
                </div>

                {(marksStudents.length > 0 ? marksStudents : students).map((st, idx) => {
                  const u = (st.usn || '').trim().toUpperCase();
                  const val = ctaMarksState[u] ?? 0;
                  return (
                    <div key={st.usn} className="px-5 py-3 text-xs grid grid-cols-12 items-center hover:bg-[#F8F9FA] transition-colors">
                      <span className="col-span-1 text-stone-400 font-mono">{idx + 1}</span>
                      <span className="col-span-3 font-mono font-bold text-[#111827]">{st.usn}</span>
                      <span className="col-span-5 font-semibold text-[#111827]">{st.fullName || st.name}</span>
                      <div className="col-span-3 flex justify-end items-center space-x-2">
                        <input
                          type="number"
                          step="1"
                          min="0"
                          max="10"
                          value={val}
                          onChange={(e) => {
                            const num = Math.min(10, Math.max(0, Math.round(Number(e.target.value) || 0)));
                            setCtaMarksState(prev => ({ ...prev, [u]: num }));
                          }}
                          className="w-20 px-3 py-1.5 rounded-lg border border-stone-200 text-xs text-right font-mono font-bold text-[#111827] focus:outline-none focus:ring-2 focus:ring-[#D95D39]/20 focus:border-[#D95D39] bg-white"
                        />
                        <span className="text-xs font-bold text-stone-400">/ 10</span>
                      </div>
                    </div>
                  );
                })}
              </div>
            )}
            </fieldset>

            {!isHOD && (
              <div className="flex justify-end pt-2">
                <motion.button
                  whileHover={{ scale: 1.02 }}
                  whileTap={{ scale: 0.98 }}
                  type="submit"
                  disabled={submittingMarks}
                  className="bg-[#D95D39] hover:bg-[#C84B28] text-white font-semibold text-xs px-6 py-3 rounded-xl transition-all shadow-sm flex items-center space-x-2 disabled:opacity-60"
                >
                  <Save className="w-4 h-4 text-white" />
                  <span>{submittingMarks ? `Saving ${assessmentType}...` : `Save & Lock ${assessmentType} Marks`}</span>
                </motion.button>
              </div>
            )}
          </form>
        </motion.div>
      )}

      {/* ============================================================ */}
      {/* 3. DEDICATED STUDENT MENTOR LIST TAB (69 STUDENTS) */}
      {/* ============================================================ */}
      {activeSection === 'mentors' && (() => {
        const fullCohort = mentorsList.length > 0 ? mentorsList : SAMPLE_STUDENTS;

        // Distinct mentors list for dropdown
        const distinctMentors = Array.from(new Set(fullCohort.map(s => s.mentorName || s.mentor).filter(Boolean))).sort();

        // Filtered cohort
        const filteredStudents = fullCohort.filter(st => {
          const mentor = (st.mentorName || st.mentor || '').trim();
          const usn = (st.usn || '').toLowerCase();
          const name = (st.fullName || st.name || '').toLowerCase();
          const q = mentorSearch.toLowerCase().trim();

          const matchesSearch = !q || usn.includes(q) || name.includes(q) || mentor.toLowerCase().includes(q);
          const matchesMentor = mentorFilter === 'ALL' || mentor === mentorFilter;

          return matchesSearch && matchesMentor;
        });

        const adsCount = fullCohort.filter(s => (s.electiveCourse || s.elective) === 'ADS').length;
        const hciCount = fullCohort.filter(s => (s.electiveCourse || s.elective) === 'HCI').length;

        return (
          <motion.div 
            initial={{ opacity: 0, y: 12 }}
            animate={{ opacity: 1, y: 0 }}
            className="bg-white rounded-3xl p-6 sm:p-8 card-elevation border border-stone-200 space-y-6"
          >
            {/* Header */}
            <div className="border-b border-stone-100 pb-5">
              <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
                <div>
                  <div className="flex items-center space-x-2">
                    <h3 className="text-base font-bold text-[#111827] tracking-tight">
                      Department Student Mentorship Directory (69 Students)
                    </h3>
                    <span className="text-[11px] font-bold px-2.5 py-0.5 rounded-full bg-[#F4EFEA] text-[#111827] border border-stone-200">
                      5th Semester Section A
                    </span>
                  </div>
                  <p className="text-xs text-[#4B5563] mt-0.5">
                    Official SDMCET faculty mentor-mentee mapping for all 69 students (USN 2SD24IS001 to 2SD24IS070, skipping 032).
                  </p>
                </div>

                <div className="flex items-center space-x-2">
                  <span className="text-xs font-semibold px-3 py-1 rounded-xl bg-[#F4EFEA] text-[#111827] border border-stone-200">
                    Faculty Ratio: ~6:1
                  </span>
                </div>
              </div>

              {/* Metrics Summary Cards */}
              <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 mt-4">
                <div className="p-4 rounded-2xl bg-[#F8F9FA] border border-stone-200">
                  <span className="text-[11px] font-semibold text-[#4B5563] block">Total Students</span>
                  <span className="text-xl font-extrabold text-[#111827] mt-0.5 block">{fullCohort.length}</span>
                  <span className="text-[10px] text-stone-400">Enrolled Batch</span>
                </div>

                <div className="p-4 rounded-2xl bg-[#F8F9FA] border border-stone-200">
                  <span className="text-[11px] font-semibold text-[#4B5563] block">Faculty Mentors</span>
                  <span className="text-xl font-extrabold text-[#111827] mt-0.5 block">{distinctMentors.length}</span>
                  <span className="text-[10px] text-stone-400">Department Faculty</span>
                </div>

                <div className="p-4 rounded-2xl bg-[#F8F9FA] border border-stone-200">
                  <span className="text-[11px] font-semibold text-[#4B5563] block">ADS Elective Cohort</span>
                  <span className="text-xl font-extrabold text-[#111827] mt-0.5 block">{adsCount}</span>
                  <span className="text-[10px] text-stone-400">Prof. Arati Nayak</span>
                </div>

                <div className="p-4 rounded-2xl bg-[#F8F9FA] border border-stone-200">
                  <span className="text-[11px] font-semibold text-[#4B5563] block">HCI Elective Cohort</span>
                  <span className="text-xl font-extrabold text-[#111827] mt-0.5 block">{hciCount}</span>
                  <span className="text-[10px] text-stone-400">Dr. Varsha Jadhav</span>
                </div>
              </div>
            </div>

            {/* Quick Search & Filter Bar */}
            <div className="p-4 rounded-2xl bg-[#F8F9FA] border border-stone-200 space-y-3">
              <div className="grid grid-cols-1 sm:grid-cols-12 gap-3 items-center">
                {/* Search by student name, USN, or mentor */}
                <div className="sm:col-span-7 relative">
                  <Search className="w-4 h-4 text-stone-400 absolute left-3.5 top-1/2 -translate-y-1/2" />
                  <input
                    type="text"
                    value={mentorSearch}
                    onChange={(e) => setMentorSearch(e.target.value)}
                    placeholder="Search by student name, USN, or mentor name (e.g. Aditya or Dr. Jagadeesh)..."
                    className="w-full pl-10 pr-4 py-2.5 rounded-xl border border-stone-200 text-xs text-[#111827] focus:outline-none focus:ring-2 focus:ring-[#D95D39]/20 focus:border-[#D95D39] bg-white shadow-2xs"
                  />
                  {mentorSearch && (
                    <button
                      type="button"
                      onClick={() => setMentorSearch('')}
                      className="absolute right-3 top-1/2 -translate-y-1/2 text-stone-400 hover:text-[#111827]"
                    >
                      <X className="w-3.5 h-3.5" />
                    </button>
                  )}
                </div>

                {/* Filter by Faculty Mentor */}
                <div className="sm:col-span-5 flex items-center space-x-2">
                  <select
                    value={mentorFilter}
                    onChange={(e) => setMentorFilter(e.target.value)}
                    className="w-full px-3 py-2.5 rounded-xl border border-stone-200 text-xs font-semibold text-[#111827] focus:outline-none focus:ring-2 focus:ring-[#D95D39]/20 focus:border-[#D95D39] bg-white shadow-2xs"
                  >
                    <option value="ALL">All Mentors (All 11 Faculty)</option>
                    {distinctMentors.map(m => (
                      <option key={m} value={m}>{m}</option>
                    ))}
                  </select>

                  <button
                    type="button"
                    onClick={() => {
                      setMentorSearch('');
                      setMentorFilter('ALL');
                    }}
                    className="p-2.5 rounded-xl border border-stone-200 bg-white hover:bg-stone-50 text-[#4B5563] shadow-2xs shrink-0"
                    title="Reset Mentor Filters"
                  >
                    <RefreshCw className="w-3.5 h-3.5" />
                  </button>
                </div>
              </div>

              {/* Status Indicator */}
              <div className="flex items-center justify-between text-xs text-[#4B5563] pt-1 border-t border-stone-200/60">
                <span>Showing <strong>{filteredStudents.length}</strong> of {fullCohort.length} Students</span>
                {currentUser?.fullName && (
                  <span className="text-[11px] text-[#D95D39] font-semibold">
                    Tip: Your assigned mentees are tagged with "Your Mentee"
                  </span>
                )}
              </div>
            </div>

            {/* Complete 69 Students Mentor Mapping Table */}
            <div className="border border-stone-200 rounded-2xl overflow-hidden divide-y divide-stone-100 shadow-2xs">
              <div className="bg-[#F8F9FA] px-5 py-3 text-xs font-bold text-[#4B5563] grid grid-cols-12 sticky top-0 z-10">
                <span className="col-span-1">#</span>
                <span className="col-span-2">USN</span>
                <span className="col-span-3">Student Full Name</span>
                <span className="col-span-3">Assigned Faculty Mentor</span>
                <span className="col-span-1 text-center">Elective</span>
                <span className="col-span-2 text-right">Semester & Section</span>
              </div>

              <div className="max-h-[500px] overflow-y-auto divide-y divide-stone-100">
                {filteredStudents.length > 0 ? (
                  filteredStudents.map((st, idx) => {
                    const mentorName = st.mentorName || st.mentor || 'Dr. Jagadeesh Pujari';
                    const isMyMentee = currentUser?.fullName && mentorName.toLowerCase().includes(currentUser.fullName.toLowerCase());
                    const elective = st.electiveCourse || st.elective || (SAMPLE_STUDENTS.find(s => s.usn === st.usn)?.elective) || 'HCI';

                    return (
                      <div 
                        key={st.usn}
                        className={`px-5 py-3 text-xs grid grid-cols-12 items-center transition-colors ${
                          isMyMentee ? 'bg-[#FFF9F7] hover:bg-[#FCEEEA]' : 'hover:bg-[#F8F9FA]'
                        }`}
                      >
                        <span className="col-span-1 text-stone-400 font-mono text-[11px]">{idx + 1}</span>
                        <span className="col-span-2 font-mono font-bold text-[#111827]">{st.usn}</span>
                        <div className="col-span-3">
                          <span className="font-semibold text-[#111827] block">{st.fullName || st.name}</span>
                          <span className="text-[10px] text-stone-400 font-mono block">{st.email || `${st.usn.toLowerCase()}@sdmcet.ac.in`}</span>
                        </div>
                        <div className="col-span-3 flex items-center space-x-2">
                          <div className="w-6 h-6 rounded-lg bg-[#F4EFEA] border border-stone-200 flex items-center justify-center shrink-0">
                            <GraduationCap className="w-3.5 h-3.5 text-[#D95D39]" />
                          </div>
                          <div>
                            <span className="font-bold text-[#111827] block text-xs">{mentorName}</span>
                            {isMyMentee && (
                              <span className="text-[9px] font-extrabold px-1.5 py-0.2 rounded-full bg-[#D95D39] text-white inline-block">
                                Your Mentee
                              </span>
                            )}
                          </div>
                        </div>
                        <div className="col-span-1 text-center">
                          <span className="text-[10px] font-bold px-2 py-0.5 rounded-full bg-[#F4EFEA] text-[#111827] border border-stone-200">
                            {elective}
                          </span>
                        </div>
                        <div className="col-span-2 text-right">
                          <span className="text-xs font-semibold text-[#4B5563]">5th Sem • Sec A</span>
                        </div>
                      </div>
                    );
                  })
                ) : (
                  <div className="py-12 text-center text-[#4B5563] space-y-2">
                    <Users className="w-8 h-8 text-stone-300 mx-auto" />
                    <p className="text-xs font-bold text-[#111827]">No Students Found</p>
                    <p className="text-[11px] text-stone-400">
                      No student records match search: <strong>"{mentorSearch}"</strong> {mentorFilter !== 'ALL' && `with Mentor: "${mentorFilter}"`}.
                    </p>
                    <button
                      type="button"
                      onClick={() => {
                        setMentorSearch('');
                        setMentorFilter('ALL');
                      }}
                      className="px-3.5 py-1.5 rounded-xl text-xs font-semibold bg-[#F4EFEA] text-[#111827] border border-stone-200 hover:bg-[#EADBCE] mt-2"
                    >
                      Clear Filters
                    </button>
                  </div>
                )}
              </div>
            </div>
          </motion.div>
        );
      })()}

      {/* ============================================================ */}
      {/* 3. UPLOAD NOTES & MATERIAL */}
      {/* ============================================================ */}
      {activeSection === 'notes' && (
        <motion.div 
          initial={{ opacity: 0, y: 12 }}
          animate={{ opacity: 1, y: 0 }}
          className="bg-white rounded-3xl p-6 sm:p-8 card-elevation border border-stone-200 space-y-6"
        >
          <div className="border-b border-stone-100 pb-4">
            <h3 className="text-base font-bold text-[#111827] tracking-tight">
              {isHOD ? 'Departmental Study Materials & Lab Manuals (Read-Only)' : 'Upload Course Study Materials & Lab Manuals'}
            </h3>
            <p className="text-xs text-[#4B5563]">
              {isHOD
                ? 'Inspect and download lecture notes, question banks, and solution manuals shared across department courses'
                : 'Share lecture notes, question banks, and solution manuals with students'}
            </p>
          </div>

          {!isHOD ? (
            <form onSubmit={handleUploadSubmit} className="space-y-4 max-w-2xl">
              <div>
                <label className="block text-xs font-semibold text-[#111827] mb-1.5">Material Title</label>
                <input
                  type="text"
                  value={uploadTitle}
                  onChange={(e) => setUploadTitle(e.target.value)}
                  placeholder="e.g. Advanced Data Structures - Module 3: Splay Trees & Fibonacci Heaps"
                  className="w-full px-3.5 py-2.5 rounded-xl border border-stone-200 text-xs text-[#111827] focus:outline-none focus:ring-2 focus:ring-[#D95D39]/20 focus:border-[#D95D39] bg-white shadow-2xs"
                  required
                />
              </div>

              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div>
                  <label className="block text-xs font-semibold text-[#111827] mb-1.5">Course Code</label>
                  <select
                    value={uploadCourse}
                    onChange={(e) => setUploadCourse(e.target.value)}
                    className="w-full px-3 py-2 rounded-xl border border-stone-200 text-xs text-[#111827] focus:outline-none focus:ring-2 focus:ring-[#D95D39]/20 focus:border-[#D95D39] bg-white shadow-2xs"
                  >
                    {permittedCourses.map(c => (
                      <option key={c.code} value={c.code}>{c.code} - {c.name}</option>
                    ))}
                  </select>
                </div>

                <div>
                  <label className="block text-xs font-semibold text-[#111827] mb-1.5">Module / Component</label>
                  <select
                    value={uploadModule}
                    onChange={(e) => setUploadModule(e.target.value)}
                    className="w-full px-3 py-2 rounded-xl border border-stone-200 text-xs text-[#111827] focus:outline-none focus:ring-2 focus:ring-[#D95D39]/20 focus:border-[#D95D39] bg-white shadow-2xs"
                  >
                    <option>Module 1</option>
                    <option>Module 2</option>
                    <option>Module 3</option>
                    <option>Module 4</option>
                    <option>Module 5</option>
                    <option>Lab Manual</option>
                    <option>Question Bank</option>
                  </select>
                </div>
              </div>

              <div>
                <label className="block text-xs font-semibold text-[#111827] mb-1.5">Attach Document (PDF, PPTX, DOCX) *</label>
                <input
                  ref={uploadInputRef}
                  type="file"
                  accept=".pdf,.ppt,.pptx,.doc,.docx,.txt"
                  onChange={(e) => setUploadFile(e.target.files[0] || null)}
                  className="w-full px-3 py-2 rounded-xl border border-dashed border-stone-300 text-xs text-[#4B5563] focus:outline-none bg-[#F8F9FA]"
                  required
                />
              </div>

              <div className="pt-2">
                <motion.button
                  whileHover={{ scale: 1.02 }}
                  whileTap={{ scale: 0.98 }}
                  type="submit"
                  disabled={uploadingMaterial}
                  className="bg-[#D95D39] hover:bg-[#C84B28] text-white font-semibold text-xs px-6 py-2.5 rounded-xl transition-all shadow-sm flex items-center space-x-2 disabled:opacity-60"
                >
                  <FileUp className="w-4 h-4 text-white" />
                  <span>{uploadingMaterial ? 'Uploading to Server...' : 'Upload to Student Portal'}</span>
                </motion.button>
              </div>
            </form>
          ) : (
            <div className="p-3.5 rounded-xl bg-[#F4EFEA] border border-[#EADBCE] text-xs text-[#111827]">
              <strong className="text-[#C84B28]">HOD Read-Only Audit Mode:</strong> Uploading or deleting study materials is restricted to subject faculty. You can preview and download all uploaded materials below.
            </div>
          )}

          {/* Repository Materials Listing & Clean Empty State */}
          <div className="pt-6 border-t border-stone-200 space-y-4">
            <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
              <div>
                <h4 className="text-sm font-bold text-[#111827]">Uploaded Course Materials & Lab Manuals</h4>
                <p className="text-xs text-[#4B5563]">Active documents available for student download in real time</p>
              </div>

              {/* Sub-Category Filter */}
              {(() => {
                const lecCount = facultyMaterials.filter(m => !isLabMaterial(m)).length;
                const labCount = facultyMaterials.filter(m => isLabMaterial(m)).length;
                return (
                  <div className="flex items-center space-x-1.5 bg-[#F8F9FA] p-1.5 rounded-xl border border-stone-200 self-start sm:self-auto">
                    {[
                      { id: 'all', label: 'All Files', count: facultyMaterials.length },
                      { id: 'lecture', label: 'Lecture Notes', count: lecCount },
                      { id: 'lab', label: 'Lab Manuals', count: labCount }
                    ].map(cat => (
                      <button
                        key={cat.id}
                        type="button"
                        onClick={() => setMaterialCategory(cat.id)}
                        className={`px-2.5 py-1 rounded-lg text-xs font-semibold transition-all flex items-center space-x-1.5 ${
                          materialCategory === cat.id
                            ? 'bg-[#111827] text-white shadow-2xs'
                            : 'text-[#4B5563] hover:text-[#111827]'
                        }`}
                      >
                        <span>{cat.label}</span>
                        <span className={`text-[10px] px-1.5 py-0.2 rounded-full font-bold ${
                          materialCategory === cat.id ? 'bg-white/20 text-white' : 'bg-stone-200 text-[#4B5563]'
                        }`}>
                          {cat.count}
                        </span>
                      </button>
                    ))}
                  </div>
                );
              })()}
            </div>

            {/* Search Uploaded Materials */}
            <div className="relative">
              <Search className="w-4 h-4 text-stone-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" />
              <input
                type="text"
                value={materialSearch}
                onChange={(e) => setMaterialSearch(e.target.value)}
                placeholder="Search uploaded notes by title, subject code, module, or file name..."
                aria-label="Search uploaded course materials"
                className="w-full pl-10 pr-9 py-2 rounded-xl bg-[#F8F9FA] border border-stone-200 text-xs text-[#111827] placeholder:text-stone-400 focus:outline-none focus:border-[#D95D39] focus:bg-white transition-all"
              />
              {materialSearch && (
                <button
                  type="button"
                  onClick={() => setMaterialSearch('')}
                  aria-label="Clear material search"
                  className="absolute right-2.5 top-1/2 -translate-y-1/2 p-1 rounded-full text-stone-400 hover:text-[#111827] hover:bg-stone-200/70 transition-colors"
                >
                  <X className="w-3.5 h-3.5" />
                </button>
              )}
            </div>

            {/* List or Empty State */}
            {(() => {
              const filtered = filterStudyResources(facultyMaterials, materialCategory, materialSearch);
              const hasSearch = Boolean(materialSearch.trim());

              if (filtered.length === 0) {
                return (
                  <div className="py-10 text-center space-y-2 bg-[#F8F9FA] rounded-2xl border border-dashed border-stone-200">
                    <div className="w-10 h-10 rounded-xl bg-[#F4EFEA] text-[#D95D39] flex items-center justify-center mx-auto border border-[#EADBCE]">
                      <BookOpen className="w-5 h-5 text-[#D95D39]" />
                    </div>
                    <div className="space-y-1">
                      <h5 className="text-xs font-bold text-[#111827]">
                        {hasSearch
                          ? `No uploaded materials matching "${materialSearch.trim()}"`
                          : materialCategory === 'lecture'
                          ? 'No lecture notes uploaded yet'
                          : materialCategory === 'lab'
                          ? 'No lab manuals uploaded yet'
                          : 'No study materials or lab manuals uploaded yet'}
                      </h5>
                      <p className="text-[11px] text-[#4B5563] max-w-sm mx-auto">
                        {hasSearch
                          ? 'Try a different keyword or clear the search box to see all uploaded materials.'
                          : 'Use the upload form above to attach PDF, PPTX, or DOCX lecture notes or lab manuals for your students.'}
                      </p>
                      {hasSearch && (
                        <div className="pt-1.5">
                          <button
                            type="button"
                            onClick={() => { setMaterialSearch(''); setMaterialCategory('all'); }}
                            className="text-xs font-semibold px-3 py-1 rounded-lg bg-[#D95D39] text-white hover:bg-[#C84B28] transition-colors cursor-pointer"
                          >
                            Clear Search
                          </button>
                        </div>
                      )}
                    </div>
                  </div>
                );
              }

              return (
                <div className="border border-stone-200 rounded-2xl overflow-hidden divide-y divide-stone-100 shadow-2xs">
                  <div className="bg-[#F8F9FA] px-4 py-2.5 text-xs font-bold text-[#4B5563] grid grid-cols-12">
                    <span className="col-span-2">Course</span>
                    <span className="col-span-4">Document Title</span>
                    <span className="col-span-2">Module</span>
                    <span className="col-span-2">Size</span>
                    <span className="col-span-2 text-right">Actions</span>
                  </div>
                  {filtered.map(m => (
                    <div key={m.id} className="px-4 py-3 text-xs grid grid-cols-12 items-center hover:bg-[#F8F9FA] transition-colors">
                      <div className="col-span-2">
                        <span className="font-mono font-bold text-[#111827] bg-[#F4EFEA] border border-stone-200 px-2 py-0.5 rounded text-[11px]">
                          {m.courseCode}
                        </span>
                      </div>
                      <div className="col-span-4 font-semibold text-[#111827] pr-2 truncate" title={m.title}>
                        {m.title}
                      </div>
                      <div className="col-span-2">
                        <span className="text-[11px] font-semibold text-[#4B5563] bg-stone-100 px-2 py-0.5 rounded border border-stone-200">
                          {m.moduleNumber || 'General'}
                        </span>
                      </div>
                      <div className="col-span-2 font-mono text-[11px] text-[#4B5563]">
                        {m.fileSize || '1.5 MB'} • {m.fileType || 'PDF'}
                      </div>
                      <div className="col-span-2 flex items-center justify-end space-x-1.5">
                        <a
                          href={resolveBackendUrl(m.fileUrl || (m.id ? `/api/resources/file/${m.id}` : '#'))}
                          target="_blank"
                          rel="noreferrer"
                          download={m.fileName || true}
                          title="Download file"
                          className="p-1.5 rounded-lg bg-[#F4EFEA] text-[#111827] hover:bg-[#D95D39] hover:text-white border border-stone-200 transition-colors"
                        >
                          <Download className="w-3.5 h-3.5" />
                        </a>
                        {!isHOD && (
                          <button
                            type="button"
                            onClick={() => handleDeleteResource(m.id, m.title)}
                            title="Delete file"
                            className="p-1.5 rounded-lg bg-red-50 text-red-600 hover:bg-red-600 hover:text-white border border-red-200 transition-colors"
                          >
                            <Trash2 className="w-3.5 h-3.5" />
                          </button>
                        )}
                      </div>
                    </div>
                  ))}
                </div>
              );
            })()}
          </div>
        </motion.div>
      )}

      {/* ============================================================ */}
      {/* 4. POST ANNOUNCEMENTS */}
      {/* ============================================================ */}
      {activeSection === 'announcements' && (
        <motion.div 
          initial={{ opacity: 0, y: 12 }}
          animate={{ opacity: 1, y: 0 }}
          className="bg-white rounded-3xl p-6 sm:p-8 card-elevation border border-stone-200 space-y-6"
        >
          <div className="border-b border-stone-100 pb-4">
            <h3 className="text-base font-bold text-[#111827] tracking-tight">
              {isHOD ? 'Departmental Notice Board (Read-Only)' : 'Broadcast Departmental Notice'}
            </h3>
            <p className="text-xs text-[#4B5563]">
              {isHOD
                ? 'Inspect active exam notifications, placement updates, and academic deadlines posted across the department'
                : 'Publish exam notifications, placement updates, and academic deadlines'}
            </p>
          </div>

          {!isHOD ? (
            <form onSubmit={handleAnnouncementSubmit} className="space-y-4 max-w-2xl">
              <div>
                <label className="block text-xs font-semibold text-[#111827] mb-1.5">Notice Heading</label>
                <input
                  type="text"
                  value={noticeTitle}
                  onChange={(e) => setNoticeTitle(e.target.value)}
                  placeholder="e.g. Schedule for Lab CIE-2 Exam & Seating Allotment"
                  className="w-full px-3.5 py-2.5 rounded-xl border border-stone-200 text-xs text-[#111827] focus:outline-none focus:ring-2 focus:ring-[#D95D39]/20 focus:border-[#D95D39] bg-white shadow-2xs"
                  required
                />
              </div>

              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div>
                  <label className="block text-xs font-semibold text-[#111827] mb-1.5">Category</label>
                  <select
                    value={noticeCategory}
                    onChange={(e) => setNoticeCategory(e.target.value)}
                    className="w-full px-3 py-2 rounded-xl border border-stone-200 text-xs text-[#111827] focus:outline-none focus:ring-2 focus:ring-[#D95D39]/20 focus:border-[#D95D39] bg-white shadow-2xs"
                  >
                    <option>Academic</option>
                    <option>Examination</option>
                    <option>Placement</option>
                    <option>Event</option>
                  </select>
                </div>

                <div>
                  <label className="block text-xs font-semibold text-[#111827] mb-1.5">Urgency Level</label>
                  <select
                    value={noticeUrgency}
                    onChange={(e) => setNoticeUrgency(e.target.value)}
                    className="w-full px-3 py-2 rounded-xl border border-stone-200 text-xs text-[#111827] focus:outline-none focus:ring-2 focus:ring-[#D95D39]/20 focus:border-[#D95D39] bg-white shadow-2xs"
                  >
                    <option>Normal</option>
                    <option>High</option>
                    <option>Urgent</option>
                  </select>
                </div>
              </div>

              <div>
                <label className="block text-xs font-semibold text-[#111827] mb-1.5">Detailed Message</label>
                <textarea
                  rows={4}
                  value={noticeContent}
                  onChange={(e) => setNoticeContent(e.target.value)}
                  placeholder="Write the comprehensive notification body..."
                  className="w-full px-3.5 py-2.5 rounded-xl border border-stone-200 text-xs text-[#111827] focus:outline-none focus:ring-2 focus:ring-[#D95D39]/20 focus:border-[#D95D39] bg-white shadow-2xs"
                  required
                />
              </div>

              <div className="pt-2">
                <motion.button
                  whileHover={{ scale: 1.02 }}
                  whileTap={{ scale: 0.98 }}
                  type="submit"
                  disabled={postingNotice}
                  className="bg-[#D95D39] hover:bg-[#C84B28] text-white font-semibold text-xs px-6 py-2.5 rounded-xl transition-all shadow-sm flex items-center space-x-2 disabled:opacity-60"
                >
                  <Send className="w-4 h-4 text-white" />
                  <span>{postingNotice ? 'Publishing Notice...' : 'Broadcast to Notice Board'}</span>
                </motion.button>
              </div>
            </form>
          ) : (
            <div className="p-3.5 rounded-xl bg-[#F4EFEA] border border-[#EADBCE] text-xs text-[#111827]">
              <strong className="text-[#C84B28]">HOD Read-Only Audit Mode:</strong> Publishing or removing department notices is restricted to faculty members. You can inspect all live notices below.
            </div>
          )}

          {/* Active Published Notices */}
          <div className="pt-6 border-t border-stone-200 space-y-3">
            <div className="flex items-center justify-between">
              <h4 className="text-sm font-bold text-[#111827]">Published Department Notices ({facultyAnnouncements.length})</h4>
            </div>
            {facultyAnnouncements.length > 0 ? (
              <div className="space-y-3">
                {facultyAnnouncements.map(ann => (
                  <div key={ann.id} className="p-4 rounded-2xl bg-[#F8F9FA] border border-stone-200 flex items-start justify-between gap-4">
                    <div className="space-y-1">
                      <div className="flex items-center space-x-2">
                        <span className="text-[10px] font-bold px-2 py-0.5 rounded-full bg-white border border-stone-200 text-[#111827]">
                          {ann.category} • {ann.urgency}
                        </span>
                        <span className="text-[11px] text-[#4B5563]">By {ann.authorName}</span>
                      </div>
                      <h5 className="text-xs font-bold text-[#111827]">{ann.title}</h5>
                      <p className="text-xs text-[#4B5563]">{ann.content}</p>
                    </div>
                    {!isHOD && (
                      <button
                        type="button"
                        onClick={() => handleDeleteAnnouncement(ann.id, ann.title)}
                        title="Delete announcement"
                        className="p-1.5 rounded-lg bg-red-50 text-red-600 hover:bg-red-600 hover:text-white border border-red-200 shrink-0 transition-colors"
                      >
                        <Trash2 className="w-3.5 h-3.5" />
                      </button>
                    )}
                  </div>
                ))}
              </div>
            ) : (
              <p className="text-xs text-[#4B5563]">No active announcements posted yet.</p>
            )}
          </div>
        </motion.div>
      )}

      {/* ============================================================ */}
      {/* 5. STUDENT FEEDBACK REVIEW (STRICT RBAC) */}
      {/* ============================================================ */}
      {activeSection === 'feedback' && (
        <motion.div 
          initial={{ opacity: 0, y: 12 }}
          animate={{ opacity: 1, y: 0 }}
          className="bg-white rounded-3xl p-6 sm:p-8 card-elevation border border-stone-200 space-y-6"
        >
          <div className="border-b border-stone-100 pb-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
            <div>
              <h3 className="text-base font-bold text-[#111827] tracking-tight">Student Course Evaluation & Feedback</h3>
              <p className="text-xs text-[#4B5563]">
                {isHOD 
                  ? 'HOD Master View: Authorized to inspect student reviews across all 11 faculty members in the department.'
                  : `Strict Isolation: You are viewing confidential feedback submitted exclusively for ${currentUser.fullName || currentUser.username}.`}
              </p>
            </div>
            <span className="text-xs font-semibold px-3 py-1 rounded-full border bg-[#F4EFEA] text-[#111827] border-stone-200">
              {isHOD ? 'Universal Administrative Audit' : 'Faculty Feedback Isolated'}
            </span>
          </div>

          <div className="space-y-4">
            {feedbackList && feedbackList.length > 0 ? (
              feedbackList.map((fb) => (
                <div key={fb.id} className="p-5 rounded-2xl bg-[#F8F9FA] border border-stone-200 space-y-3">
                  <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
                    <div className="flex items-center space-x-2">
                      <span className="font-mono text-xs font-bold text-[#111827] bg-[#F4EFEA] border border-stone-200 px-2 py-0.5 rounded-lg">
                        {fb.courseCode}
                      </span>
                      <span className="text-xs font-semibold text-[#111827]">
                        Instructor: <strong>{fb.facultyName}</strong>
                      </span>
                    </div>
                    <div className="flex items-center space-x-3 text-xs text-[#4B5563]">
                      <span>Content: <strong className="text-[#111827]">{fb.contentRating}/5</strong></span>
                      <span>Delivery: <strong className="text-[#111827]">{fb.deliveryRating}/5</strong></span>
                      <span>Lab: <strong className="text-[#111827]">{fb.labRating}/5</strong></span>
                    </div>
                  </div>

                  <p className="text-xs text-[#4B5563] italic bg-white p-3 rounded-xl border border-stone-200">
                    "{fb.comments}"
                  </p>

                  {fb.facultyResponse ? (
                    <div className="bg-[#F4EFEA] text-[#111827] p-3 rounded-xl border border-[#EADBCE] text-xs">
                      <span className="font-bold text-[#C84B28] block text-[11px] uppercase tracking-wider mb-0.5">
                        {isHOD ? 'Instructor Response:' : 'Your Response:'}
                      </span>
                      {fb.facultyResponse}
                    </div>
                  ) : !isHOD ? (
                    <div className="flex items-center space-x-2 pt-1">
                      <input
                        type="text"
                        placeholder="Add an official instructor acknowledgment response..."
                        value={replyText[fb.id] || ''}
                        onChange={(e) => setReplyText({ ...replyText, [fb.id]: e.target.value })}
                        className="flex-1 px-3 py-1.5 rounded-lg border border-stone-200 text-xs bg-white focus:outline-none focus:ring-2 focus:ring-[#D95D39]/20 focus:border-[#D95D39]"
                      />
                      <motion.button
                        whileHover={{ scale: 1.02 }}
                        whileTap={{ scale: 0.98 }}
                        onClick={() => handleReplyFeedback(fb.id)}
                        className="bg-[#D95D39] hover:bg-[#C84B28] text-white text-xs font-semibold px-4 py-1.5 rounded-lg"
                      >
                        Reply
                      </motion.button>
                    </div>
                  ) : (
                    <span className="text-[11px] font-medium text-stone-500 italic block pt-1">
                      Awaiting instructor acknowledgment response (HOD Read-Only View).
                    </span>
                  )}
                </div>
              ))
            ) : (
              <div className="py-10 text-center space-y-2 bg-[#F8F9FA] rounded-2xl border border-dashed border-stone-200 text-[#4B5563] text-xs">
                <MessageSquare className="w-8 h-8 text-stone-400 mx-auto" />
                <p className="font-semibold text-[#111827]">No Student Feedback Records Yet</p>
                <p className="text-[11px]">Feedback submitted by students for your course will appear here confidentially.</p>
              </div>
            )}
          </div>
        </motion.div>
      )}
    </div>
  );
}
