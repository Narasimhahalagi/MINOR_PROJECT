import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { 
  CheckCircle2, 
  Award, 
  BookOpen, 
  Bell, 
  MessageSquare, 
  Download, 
  Clock, 
  Send,
  Star,
  GraduationCap,
  FileText,
  RefreshCw,
  AlertCircle,
  Search,
  X
} from 'lucide-react';
import api, { resolveBackendUrl } from '../services/api';
import { SAMPLE_STUDENTS, getCourseCredits, isLabMaterial, filterStudyResources } from '../data/sdmcetData';
import { buildStudentAcademicWorkbook, downloadWorkbookAsXls } from '../utils/excelExport';

export default function StudentDashboard({ currentUser }) {
  const [activeTab, setActiveTab] = useState('attendance');
  const [attendance, setAttendance] = useState(null);
  const [marks, setMarks] = useState([]);
  const [resources, setResources] = useState([]);
  const [notesCategory, setNotesCategory] = useState('all'); // 'all' | 'lecture' | 'lab'
  const [notesSearch, setNotesSearch] = useState('');
  const [announcements, setAnnouncements] = useState([]);
  
  // Find student in verified student list for mentor info
  const studentInfo = SAMPLE_STUDENTS.find(s => 
    s.usn.toUpperCase() === (currentUser.username || '').toUpperCase()
  ) || SAMPLE_STUDENTS[0];

  const assignedMentor = currentUser.mentorName || studentInfo.mentor || "Dr. Jagadeesh Pujari";
  const defaultCourseCode = studentInfo.electiveCode || "22UISE521";
  const defaultTeacher = studentInfo.electiveTeacher || "Prof. Arati S. Nayak";

  const courseFacultyMap = {
    '22UISE521': { name: 'Prof. Arati S. Nayak', username: 'arati' },
    '22UISE522': { name: 'Dr. Varsha S Jadhav', username: 'varsha' },
    '22UISC500': { name: 'Dr. Sangappa Ramachandra Biradar', username: 'sangappa' },
    '22UISC501': { name: 'Prof. Pratibha A. Nadiger', username: 'pratibha' },
    '22UISC502': { name: 'Dr. Anita Dixit', username: 'anita' },
    '22UISL503': { name: 'Dr. Pushpalatha S. Nikkam', username: 'pushpalatha' },
    '22UISL504': { name: 'Prof. Pratibha A. Nadiger', username: 'pratibha' },
    '22URMK506': { name: 'Dr. Sachidanand S. Joshi', username: 'sachidanand' },
    '22UESK507': { name: 'Prof. Tanweer Ahmed', username: 'tanweer' }
  };

  // Feedback Form State
  const [fbCourse, setFbCourse] = useState(defaultCourseCode);
  const [fbFaculty, setFbFaculty] = useState(courseFacultyMap[defaultCourseCode]?.name || defaultTeacher);
  const [fbFacultyUsername, setFbFacultyUsername] = useState(courseFacultyMap[defaultCourseCode]?.username || 'arati');
  const [contentRating, setContentRating] = useState(5);
  const [deliveryRating, setDeliveryRating] = useState(5);
  const [labRating, setLabRating] = useState(5);
  const [comments, setComments] = useState('');
  const [fbSubmitted, setFbSubmitted] = useState(false);
  const [fbError, setFbError] = useState('');
  const [refreshingTab, setRefreshingTab] = useState(false);

  useEffect(() => {
    loadDashboardData();
  }, [currentUser]);

  // Real-time refresh when switching between live tabs
  useEffect(() => {
    if (activeTab === 'attendance') {
      refreshAttendance();
    } else if (activeTab === 'marks') {
      refreshMarks();
    } else if (activeTab === 'notes') {
      refreshResources();
    } else if (activeTab === 'announcements') {
      refreshAnnouncements();
    }
  }, [activeTab]);

  const getCleanUsn = () => (currentUser?.username || currentUser?.usn || studentInfo?.usn || '').trim().toUpperCase();

  const refreshAttendance = async () => {
    const usn = getCleanUsn();
    if (!usn) return;
    try {
      const attData = await api.getStudentAttendance(usn);
      if (attData) setAttendance(attData);
    } catch (_) {}
  };

  const refreshMarks = async () => {
    const usn = getCleanUsn();
    if (!usn) return;
    try {
      const marksData = await api.getStudentMarks(usn);
      if (marksData) setMarks(marksData);
    } catch (_) {}
  };

  const refreshResources = async () => {
    setRefreshingTab(true);
    try {
      const resData = await api.getResources(5);
      if (Array.isArray(resData)) setResources(resData);
    } catch (_) {
    } finally {
      setRefreshingTab(false);
    }
  };

  const refreshAnnouncements = async () => {
    try {
      const annData = await api.getAnnouncements();
      if (Array.isArray(annData)) setAnnouncements(annData);
    } catch (_) {}
  };

  const loadDashboardData = async () => {
    const usn = getCleanUsn();
    try {
      const [attData, marksData, resData, annData] = await Promise.all([
        api.getStudentAttendance(usn),
        api.getStudentMarks(usn),
        api.getResources(5),
        api.getAnnouncements()
      ]);

      if (attData) setAttendance(attData);
      if (marksData) setMarks(marksData);
      if (resData) setResources(resData);
      if (annData) setAnnouncements(annData);
    } catch (_) {}
  };

  const handleCourseChange = (courseCode) => {
    setFbCourse(courseCode);
    const mapped = courseFacultyMap[courseCode];
    if (mapped) {
      setFbFaculty(mapped.name);
      setFbFacultyUsername(mapped.username);
    }
  };

  const handleFeedbackSubmit = async (e) => {
    e.preventDefault();
    setFbError('');
    try {
      await api.submitFeedback({
        courseCode: fbCourse,
        facultyName: fbFaculty,
        facultyUsername: fbFacultyUsername,
        studentSemester: 5,
        contentRating,
        deliveryRating,
        labRating,
        comments
      });
      setFbSubmitted(true);
      setTimeout(() => setFbSubmitted(false), 5000);
      setComments('');
    } catch (err) {
      const msg = err.response?.data?.message || err.message || 'Could not submit feedback to server. Please check connection and try again.';
      setFbError(msg);
    }
  };

  const handleDownloadAcademicXls = () => {
    const usn = (currentUser.username || studentInfo.usn || 'STUDENT').toUpperCase();
    const wb = buildStudentAcademicWorkbook({
      studentName: currentUser.fullName || studentInfo.name,
      studentUsn: usn,
      semester: 5,
      mentor: assignedMentor,
      elective: currentUser.electiveCourse || studentInfo.elective || '',
      attendance,
      marks,
      getCourseCredits
    });
    downloadWorkbookAsXls(wb, `${usn}_Attendance_And_CIE_Marks.xls`);
  };

  return (
    <div className="space-y-8 animate-fade-in">
      {/* Student Profile Executive Banner */}
      <motion.div 
        initial={{ opacity: 0, y: 12 }}
        animate={{ opacity: 1, y: 0 }}
        className="relative overflow-hidden bg-[#111827] rounded-3xl p-6 sm:p-8 text-white border border-stone-800 shadow-xl flex flex-col md:flex-row md:items-center justify-between gap-5"
      >
        <div className="absolute top-0 right-0 w-72 h-72 bg-[#D95D39]/15 rounded-full blur-3xl pointer-events-none" />

        <div className="relative z-10 space-y-1.5">
          <div className="inline-flex items-center space-x-2 bg-white/10 px-3 py-1 rounded-full text-[11px] font-semibold text-stone-200 border border-white/15 mb-1">
            <span className="flex h-1.5 w-1.5 rounded-full bg-[#D95D39]"></span>
            <span>Student Academic Console</span>
            <span className="text-stone-400">•</span>
            <span className="text-stone-200">B.E. 5th Semester</span>
            <span className="text-stone-400">•</span>
            <span className="text-white font-bold">Section A</span>
          </div>
          <h2 className="text-2xl sm:text-3xl font-extrabold text-white tracking-tight">
            {currentUser.fullName || studentInfo.name}
          </h2>
          <div className="text-xs text-stone-300 flex flex-wrap items-center gap-2 pt-0.5">
            <span>USN: <strong className="font-mono text-white">{currentUser.username || studentInfo.usn}</strong></span>
            <span className="text-stone-500">•</span>
            <span>Department of Information Science & Engineering</span>
          </div>
        </div>

        <div className="relative z-10 flex flex-col sm:flex-row items-start sm:items-center gap-3 self-start md:self-center">
          <div className="bg-white/10 p-3.5 rounded-2xl border border-white/15 backdrop-blur-xs">
            <span className="text-[10px] text-stone-300 uppercase tracking-wider block font-semibold">Faculty Mentor (Official)</span>
            <span className="text-xs font-bold text-white">{assignedMentor}</span>
          </div>
          <motion.button
            type="button"
            whileHover={{ scale: 1.02 }}
            whileTap={{ scale: 0.98 }}
            onClick={handleDownloadAcademicXls}
            className="cursor-pointer bg-[#D95D39] hover:bg-[#C84B28] text-white text-xs font-semibold px-4 py-3 rounded-2xl shadow-sm flex items-center space-x-2 transition-colors"
          >
            <Download className="w-4 h-4 text-white" />
            <span>Download Attendance & Marks (.xls)</span>
          </motion.button>
        </div>
      </motion.div>

      {/* Navigation Sub-Tabs with Framer Motion Pill */}
      <div className="flex space-x-2 border-b border-stone-200 pb-2 overflow-x-auto">
        {[
          { id: 'attendance', label: '1. Attendance Status', icon: CheckCircle2 },
          { id: 'marks', label: '2. CIE Scores (50 Marks)', icon: Award },
          { id: 'notes', label: '3. Lecture Notes & Manuals', icon: BookOpen },
          { id: 'announcements', label: '4. Notice Board', icon: Bell },
          { id: 'feedback', label: '5. Submit Feedback', icon: MessageSquare }
        ].map((tab) => {
          const Icon = tab.icon;
          const isActive = activeTab === tab.id;
          return (
            <button
              key={tab.id}
              onClick={() => setActiveTab(tab.id)}
              className={`relative px-4 py-2.5 rounded-xl text-xs font-semibold whitespace-nowrap transition-colors flex items-center space-x-2 ${
                isActive ? 'text-white' : 'text-[#4B5563] hover:text-[#111827] hover:bg-[#F4EFEA]'
              }`}
            >
              {isActive && (
                <motion.div
                  layoutId="activeStudentTabPill"
                  className="absolute inset-0 bg-[#D95D39] rounded-xl shadow-xs"
                  transition={{ type: "spring", stiffness: 380, damping: 30 }}
                />
              )}
              <Icon className="w-4 h-4 relative z-10" />
              <span className="relative z-10">{tab.label}</span>
            </button>
          );
        })}
      </div>

      {/* ============================================================ */}
      {/* 1. ATTENDANCE OVERVIEW */}
      {/* ============================================================ */}
      {activeTab === 'attendance' && (
        <motion.div 
          initial={{ opacity: 0, y: 12 }}
          animate={{ opacity: 1, y: 0 }}
          className="space-y-6"
        >
          {/* Key Metric Highlights */}
          <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
            <motion.div 
              whileHover={{ y: -2 }}
              className="bg-white rounded-2xl p-5 card-elevation border border-stone-200 flex items-center justify-between"
            >
              <div>
                <span className="text-xs text-[#4B5563] font-semibold uppercase tracking-wider">Overall Attendance</span>
                <div className="text-3xl font-extrabold text-[#111827] mt-1">
                  {attendance ? attendance.overallPercentage : 0}%
                </div>
                <span className="text-[11px] text-[#C84B28] font-semibold">
                  {attendance && attendance.overallPercentage >= 75 ? 'Eligible for Semester Exam' : 'Semester In Progress'}
                </span>
              </div>
              <div className="w-12 h-12 rounded-xl bg-[#F4EFEA] border border-[#EADBCE] flex items-center justify-center text-[#D95D39] font-bold">
                <CheckCircle2 className="w-6 h-6 text-[#D95D39]" />
              </div>
            </motion.div>

            <motion.div 
              whileHover={{ y: -2 }}
              className="bg-white rounded-2xl p-5 card-elevation border border-stone-200 flex items-center justify-between"
            >
              <div>
                <span className="text-xs text-[#4B5563] font-semibold uppercase tracking-wider">Classes Attended</span>
                <div className="text-3xl font-extrabold text-[#111827] mt-1">
                  {attendance ? attendance.totalAttended : 0} / {attendance ? attendance.totalConducted : 0}
                </div>
                <span className="text-[11px] text-[#4B5563]">Across 5th Sem registered courses</span>
              </div>
              <div className="w-12 h-12 rounded-xl bg-[#F4EFEA] border border-stone-200 flex items-center justify-center text-[#111827]">
                <Clock className="w-6 h-6 text-[#4B5563]" />
              </div>
            </motion.div>

            <motion.div 
              whileHover={{ y: -2 }}
              className="bg-white rounded-2xl p-5 card-elevation border border-stone-200 flex items-center justify-between"
            >
              <div>
                <span className="text-xs text-[#4B5563] font-semibold uppercase tracking-wider">VTU Threshold</span>
                <div className="text-3xl font-extrabold text-[#111827] mt-1">
                  75%
                </div>
                <span className="text-[11px] text-[#4B5563]">Autonomous Standard Minimum</span>
              </div>
              <div className="w-12 h-12 rounded-xl bg-[#F4EFEA] border border-[#EADBCE] flex items-center justify-center text-[#D95D39]">
                <GraduationCap className="w-6 h-6 text-[#D95D39]" />
              </div>
            </motion.div>
          </div>

          {/* Subject-Wise Attendance Breakdown */}
          <div className="bg-white rounded-3xl p-6 sm:p-8 card-elevation border border-stone-200 space-y-4">
            <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-stone-100 pb-3">
              <div>
                <h3 className="text-base font-bold text-[#111827] tracking-tight">Subject-Wise Attendance Register</h3>
                <p className="text-xs text-[#4B5563]">Live attendance logs submitted by your course instructors</p>
              </div>
              <button
                type="button"
                onClick={handleDownloadAcademicXls}
                className="cursor-pointer bg-[#F4EFEA] hover:bg-[#EADBCE] text-[#111827] border border-[#EADBCE] text-xs font-semibold px-3.5 py-2 rounded-xl flex items-center space-x-1.5 transition-colors self-start sm:self-auto"
              >
                <Download className="w-3.5 h-3.5 text-[#D95D39]" />
                <span>Download Attendance & Marks (.xls)</span>
              </button>
            </div>

            {attendance && attendance.courses && attendance.courses.length > 0 ? (
              <div className="divide-y divide-stone-100">
                {attendance.courses.map((c) => {
                  const isShortage = c.percentage < 75;
                  return (
                    <div key={c.courseCode} className="py-4 space-y-2">
                      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-1 text-xs">
                        <div className="flex items-center flex-wrap gap-1.5">
                          <span className="font-mono font-bold text-[#111827] bg-[#F4EFEA] border border-stone-200 px-2 py-0.5 rounded-lg">
                            {c.courseCode}
                          </span>
                          {(c.credits || getCourseCredits(c.courseCode)) && (
                            <span className="text-[10px] font-semibold text-[#4B5563] bg-stone-100 border border-stone-200 px-1.5 py-0.5 rounded">
                              {c.credits || getCourseCredits(c.courseCode)} {(c.credits || getCourseCredits(c.courseCode)) === 1 ? 'Credit' : 'Credits'}
                            </span>
                          )}
                          <span className="font-bold text-[#111827]">{c.courseName}</span>
                        </div>
                        <div className="flex items-center space-x-3">
                          <span className="text-[#4B5563] font-semibold">{c.attended} / {c.conducted} Classes</span>
                          <span className={`px-2.5 py-0.5 rounded-full font-bold text-[11px] ${
                            isShortage
                              ? 'bg-[#F4EFEA] text-[#C84B28] border border-[#EADBCE]'
                              : 'bg-[#F4EFEA] text-[#111827] border border-stone-200'
                          }`}>
                            {c.percentage}% • {c.status}
                          </span>
                        </div>
                      </div>

                      <div className="w-full bg-[#F4EFEA] h-2.5 rounded-full overflow-hidden border border-stone-200">
                        <div 
                          className="h-full rounded-full transition-all duration-500 bg-[#D95D39]"
                          style={{ width: `${Math.min(c.percentage, 100)}%` }}
                        />
                      </div>
                    </div>
                  );
                })}
              </div>
            ) : (
              <div className="py-10 text-center space-y-3 bg-[#F8F9FA] rounded-2xl border border-dashed border-stone-200">
                <div className="w-10 h-10 rounded-xl bg-[#F4EFEA] text-[#111827] flex items-center justify-center mx-auto border border-stone-200">
                  <Clock className="w-5 h-5 text-[#4B5563]" />
                </div>
                <div className="space-y-1">
                  <h4 className="text-sm font-bold text-[#111827]">Fresh Session Initialized (0 Records)</h4>
                  <p className="text-xs text-[#4B5563] max-w-md mx-auto">
                    All previous mock attendance records have been wiped. Attendance percentages will update dynamically as instructors mark daily class hours.
                  </p>
                </div>
              </div>
            )}
          </div>
        </motion.div>
      )}

      {/* ============================================================ */}
      {/* 2. CIE MARKS & GRADES */}
      {/* ============================================================ */}
      {activeTab === 'marks' && (
        <motion.div 
          initial={{ opacity: 0, y: 12 }}
          animate={{ opacity: 1, y: 0 }}
          className="bg-white rounded-3xl p-6 sm:p-8 card-elevation border border-stone-200 space-y-6"
        >
          <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-stone-100 pb-4">
            <div>
              <h3 className="text-base font-bold text-[#111827] tracking-tight">Continuous Internal Evaluation (CIE) Score Sheet</h3>
              <p className="text-xs text-[#4B5563]">
                SDMCET Autonomous Scheme: 3 IAs (each out of 20) → <strong>Best 2 IAs (out of 40)</strong> + <strong>CTA (out of 10)</strong> = <strong>Total CIE (out of 50)</strong>
              </p>
            </div>
            <div className="flex items-center flex-wrap gap-2 self-start sm:self-auto">
              <span className="text-xs font-semibold px-3 py-1.5 rounded-xl bg-[#F4EFEA] text-[#111827] border border-stone-200">
                Strict Integer Grading (No Decimals)
              </span>
              <button
                type="button"
                onClick={handleDownloadAcademicXls}
                className="cursor-pointer bg-[#D95D39] hover:bg-[#C84B28] text-white text-xs font-semibold px-3.5 py-1.5 rounded-xl flex items-center space-x-1.5 transition-colors shadow-2xs"
              >
                <Download className="w-3.5 h-3.5 text-white" />
                <span>Download Attendance & Marks (.xls)</span>
              </button>
            </div>
          </div>

          {marks && marks.length > 0 ? (
            <div className="border border-stone-200 rounded-2xl overflow-hidden divide-y divide-stone-100">
              <div className="bg-[#F8F9FA] px-5 py-3 text-xs font-bold text-[#4B5563] grid grid-cols-12 text-center">
                <span className="col-span-4 text-left">Course Details</span>
                <span className="col-span-1">IA-1 (20)</span>
                <span className="col-span-1">IA-2 (20)</span>
                <span className="col-span-1">IA-3 (20)</span>
                <span className="col-span-2">Best 2 IAs (40)</span>
                <span className="col-span-1">CTA (10)</span>
                <span className="col-span-2 text-right">Total CIE (50)</span>
              </div>

              {marks.map((m) => {
                const ia1 = m.ia1 ?? '-';
                const ia2 = m.ia2 ?? '-';
                const ia3 = m.ia3 ?? '-';
                const best2 = m.bestOfTwoIa ?? (m.ia1 != null && m.ia2 != null ? m.ia1 + m.ia2 : '-');
                const cta = m.cta ?? m.assignment ?? '-';
                const total = m.totalCie ?? (typeof best2 === 'number' && typeof cta === 'number' ? best2 + cta : '-');

                return (
                  <div key={m.courseCode} className="px-5 py-3.5 text-xs grid grid-cols-12 items-center hover:bg-[#F8F9FA] transition-colors text-center">
                    <div className="col-span-4 text-left">
                      <span className="font-mono font-bold text-[#111827] mr-2">{m.courseCode}</span>
                      <span className="font-semibold text-[#111827]">{m.courseName}</span>
                    </div>
                    <div className="col-span-1">
                      <span className="font-mono font-bold text-[#111827] block">{ia1}</span>
                      {getCourseCredits(m.courseCode) !== 1 && m.ia1Q1a != null && (
                        <span className="text-[9px] text-stone-400 font-mono block" title={`Q1: ${m.ia1Q1a}+${m.ia1Q1b} | Q2: ${m.ia1Q2a}+${m.ia1Q2b} | Q3: ${m.ia1Q3a}+${m.ia1Q3b}`}>
                          {m.ia1Q1a}+{m.ia1Q1b} / {m.ia1Q2a}+{m.ia1Q2b}
                        </span>
                      )}
                    </div>
                    <div className="col-span-1">
                      <span className="font-mono font-bold text-[#111827] block">{ia2}</span>
                      {getCourseCredits(m.courseCode) !== 1 && m.ia2Q1a != null && (
                        <span className="text-[9px] text-stone-400 font-mono block" title={`Q1: ${m.ia2Q1a}+${m.ia2Q1b} | Q2: ${m.ia2Q2a}+${m.ia2Q2b} | Q3: ${m.ia2Q3a}+${m.ia2Q3b}`}>
                          {m.ia2Q1a}+{m.ia2Q1b} / {m.ia2Q2a}+{m.ia2Q2b}
                        </span>
                      )}
                    </div>
                    <span className="col-span-1 font-mono font-semibold text-[#111827]">{ia3}</span>
                    <span className="col-span-2 font-mono font-bold text-[#111827] bg-[#F4EFEA] py-1 rounded">
                      {best2} / 40
                    </span>
                    <span className="col-span-1 font-mono font-semibold text-[#111827]">{cta}</span>
                    <div className="col-span-2 text-right">
                      <span className="bg-[#D95D39] text-white font-mono font-extrabold px-3 py-1 rounded-lg text-xs shadow-2xs">
                        {total} / 50
                      </span>
                    </div>
                  </div>
                );
              })}
            </div>
          ) : (
            <div className="py-10 text-center space-y-3 bg-[#F8F9FA] rounded-2xl border border-dashed border-stone-200">
              <div className="w-10 h-10 rounded-xl bg-[#F4EFEA] text-[#111827] flex items-center justify-center mx-auto border border-stone-200">
                <Award className="w-5 h-5 text-[#D95D39]" />
              </div>
              <div className="space-y-1">
                <h4 className="text-sm font-bold text-[#111827]">Fresh Marks Sheet Initialized (0 Records)</h4>
                <p className="text-xs text-[#4B5563] max-w-md mx-auto">
                  All previous mock CIE scores have been completely wiped. Your internal assessment scores will appear here as course teachers conduct and publish IA-1, IA-2, IA-3, and CTA evaluations.
                </p>
              </div>
            </div>
          )}
        </motion.div>
      )}

      {/* ============================================================ */}
      {/* 3. LECTURE NOTES & STUDY MATERIALS */}
      {/* ============================================================ */}
      {activeTab === 'notes' && (() => {
        const lectureNotes = (resources || []).filter(r => !isLabMaterial(r));
        const labManuals = (resources || []).filter(r => isLabMaterial(r));
        const filteredResources = filterStudyResources(resources, notesCategory, notesSearch);
        const hasSearch = Boolean(notesSearch.trim());

        return (
          <motion.div 
            initial={{ opacity: 0, y: 12 }}
            animate={{ opacity: 1, y: 0 }}
            className="bg-white rounded-3xl p-6 sm:p-8 card-elevation border border-stone-200 space-y-6"
          >
            {/* Header & Sub-Category Selector */}
            <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 border-b border-stone-100 pb-4">
              <div>
                <h3 className="text-base font-bold text-[#111827] tracking-tight">Department Study Materials & Notes</h3>
                <p className="text-xs text-[#4B5563]">Verified lecture modules and lab manuals uploaded by SDMCET faculty</p>
              </div>

              {/* Category Tabs & Live Refresh */}
              <div className="flex items-center flex-wrap gap-2 self-start sm:self-auto">
              <div className="flex items-center space-x-1.5 bg-[#F8F9FA] p-1.5 rounded-2xl border border-stone-200">
                <button
                  type="button"
                  onClick={() => setNotesCategory('all')}
                  className={`px-3 py-1.5 rounded-xl text-xs font-semibold transition-all flex items-center space-x-1.5 ${
                    notesCategory === 'all'
                      ? 'bg-[#111827] text-white shadow-2xs'
                      : 'text-[#4B5563] hover:text-[#111827]'
                  }`}
                >
                  <span>All Materials</span>
                  <span className={`text-[10px] px-1.5 py-0.2 rounded-full font-bold ${
                    notesCategory === 'all' ? 'bg-white/20 text-white' : 'bg-stone-200 text-[#4B5563]'
                  }`}>
                    {resources.length}
                  </span>
                </button>

                <button
                  type="button"
                  onClick={() => setNotesCategory('lecture')}
                  className={`px-3 py-1.5 rounded-xl text-xs font-semibold transition-all flex items-center space-x-1.5 ${
                    notesCategory === 'lecture'
                      ? 'bg-[#D95D39] text-white shadow-2xs'
                      : 'text-[#4B5563] hover:text-[#111827]'
                  }`}
                >
                  <BookOpen className="w-3.5 h-3.5" />
                  <span>Lecture Notes</span>
                  <span className={`text-[10px] px-1.5 py-0.2 rounded-full font-bold ${
                    notesCategory === 'lecture' ? 'bg-white/20 text-white' : 'bg-stone-200 text-[#4B5563]'
                  }`}>
                    {lectureNotes.length}
                  </span>
                </button>

                <button
                  type="button"
                  onClick={() => setNotesCategory('lab')}
                  className={`px-3 py-1.5 rounded-xl text-xs font-semibold transition-all flex items-center space-x-1.5 ${
                    notesCategory === 'lab'
                      ? 'bg-[#D95D39] text-white shadow-2xs'
                      : 'text-[#4B5563] hover:text-[#111827]'
                  }`}
                >
                  <FileText className="w-3.5 h-3.5" />
                  <span>Lab Manuals</span>
                  <span className={`text-[10px] px-1.5 py-0.2 rounded-full font-bold ${
                    notesCategory === 'lab' ? 'bg-white/20 text-white' : 'bg-stone-200 text-[#4B5563]'
                  }`}>
                    {labManuals.length}
                  </span>
                </button>
              </div>
              <button
                type="button"
                onClick={refreshResources}
                disabled={refreshingTab}
                title="Refresh study materials"
                className="p-2 rounded-xl border border-stone-200 bg-white hover:bg-[#F4EFEA] text-[#111827] shadow-2xs transition-colors flex items-center space-x-1.5 text-xs font-semibold"
              >
                <RefreshCw className={`w-3.5 h-3.5 text-[#D95D39] ${refreshingTab ? 'animate-spin' : ''}`} />
                <span>Refresh</span>
              </button>
              </div>
            </div>

            {/* Search Bar */}
            <div className="flex flex-col sm:flex-row sm:items-center gap-3">
              <div className="relative flex-1">
                <Search className="w-4 h-4 text-stone-400 absolute left-3.5 top-1/2 -translate-y-1/2 pointer-events-none" />
                <input
                  type="text"
                  value={notesSearch}
                  onChange={(e) => setNotesSearch(e.target.value)}
                  placeholder="Search notes by title, subject code (e.g. 22UISC502), module, or faculty..."
                  aria-label="Search study materials and notes"
                  className="w-full pl-10 pr-9 py-2.5 rounded-xl bg-[#F8F9FA] border border-stone-200 text-xs sm:text-sm text-[#111827] placeholder:text-stone-400 focus:outline-none focus:border-[#D95D39] focus:bg-white transition-all"
                />
                {notesSearch && (
                  <button
                    type="button"
                    onClick={() => setNotesSearch('')}
                    aria-label="Clear notes search"
                    className="absolute right-2.5 top-1/2 -translate-y-1/2 p-1 rounded-full text-stone-400 hover:text-[#111827] hover:bg-stone-200/70 transition-colors"
                  >
                    <X className="w-3.5 h-3.5" />
                  </button>
                )}
              </div>
              {hasSearch && (
                <span className="text-xs font-medium text-[#4B5563] whitespace-nowrap">
                  Showing <strong className="text-[#111827]">{filteredResources.length}</strong> of {resources.length} files
                </span>
              )}
            </div>

            {/* List or Clean Empty State */}
            {filteredResources.length > 0 ? (
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                {filteredResources.map((r) => {
                  const isLab = isLabMaterial(r);
                  return (
                    <motion.div 
                      key={r.id}
                      whileHover={{ y: -2 }}
                      className="p-5 rounded-2xl bg-[#F8F9FA] border border-stone-200 flex flex-col justify-between hover:border-[#D95D39]/40 transition-all space-y-3"
                    >
                      <div className="space-y-1.5">
                        <div className="flex items-center space-x-2">
                          <span className="font-mono text-[11px] font-bold text-[#111827] bg-[#F4EFEA] border border-stone-200 px-2 py-0.5 rounded-lg">
                            {r.courseCode}
                          </span>
                          <span className={`text-[10px] font-semibold px-2 py-0.5 rounded-md ${
                            isLab 
                              ? 'bg-[#F4EFEA] text-[#C84B28] border border-[#EADBCE]' 
                              : 'bg-white text-[#4B5563] border border-stone-200'
                          }`}>
                            {isLab ? 'Lab Manual' : (r.moduleNumber || 'Lecture Note')}
                          </span>
                        </div>
                        <h4 className="font-bold text-xs sm:text-sm text-[#111827] leading-snug">{r.title}</h4>
                        <p className="text-[11px] text-[#4B5563]">Faculty: {r.authorName || 'Department Faculty'}</p>
                      </div>

                      <div className="pt-2 border-t border-stone-200 flex items-center justify-between text-xs">
                        <span className="text-[#4B5563] font-mono text-[11px]">{r.fileSize || '1.5 MB'} • {r.fileType || 'PDF'}</span>
                        <motion.a
                          href={resolveBackendUrl(r.fileUrl || (r.id ? `/api/resources/file/${r.id}` : '#'))}
                          target="_blank"
                          rel="noreferrer"
                          download={r.fileName || true}
                          whileHover={{ scale: 1.02 }}
                          whileTap={{ scale: 0.98 }}
                          className="bg-[#D95D39] hover:bg-[#C84B28] text-white text-xs font-semibold px-3 py-1.5 rounded-lg flex items-center space-x-1.5 transition-colors shadow-2xs"
                        >
                          <Download className="w-3.5 h-3.5 text-white" />
                          <span>Download</span>
                        </motion.a>
                      </div>
                    </motion.div>
                  );
                })}
              </div>
            ) : (
              <div className="py-12 text-center space-y-3 bg-[#F8F9FA] rounded-2xl border border-dashed border-stone-200">
                <div className="w-12 h-12 rounded-2xl bg-[#F4EFEA] text-[#D95D39] flex items-center justify-center mx-auto border border-[#EADBCE]">
                  {notesCategory === 'lab' ? (
                    <FileText className="w-6 h-6 text-[#D95D39]" />
                  ) : (
                    <BookOpen className="w-6 h-6 text-[#D95D39]" />
                  )}
                </div>
                <div className="space-y-1.5">
                  <h4 className="text-sm font-bold text-[#111827]">
                    {hasSearch
                      ? `No study materials matching "${notesSearch.trim()}"`
                      : notesCategory === 'lecture'
                      ? 'No lecture notes uploaded yet'
                      : notesCategory === 'lab'
                      ? 'No lab manuals uploaded yet'
                      : 'No study materials uploaded yet'}
                  </h4>
                  <p className="text-xs text-[#4B5563] max-w-md mx-auto leading-relaxed">
                    {hasSearch
                      ? 'Try searching by another keyword, subject code (like 22UISC502), module number, or clear your search filter.'
                      : notesCategory === 'lecture'
                      ? 'Course instructors have not uploaded lecture notes or module study materials yet. When faculty members upload lecture notes, they will appear here.'
                      : notesCategory === 'lab'
                      ? 'Lab instructors have not uploaded experimental manuals or lab guides yet. When lab faculty upload manuals, they will appear here.'
                      : 'Study materials, lecture slides, and lab manuals will appear here immediately once uploaded by your course faculty.'}
                  </p>
                  <div className="pt-2 flex items-center justify-center gap-2">
                    {hasSearch ? (
                      <button
                        type="button"
                        onClick={() => { setNotesSearch(''); setNotesCategory('all'); }}
                        className="text-xs font-semibold px-3.5 py-1.5 rounded-lg bg-[#D95D39] text-white hover:bg-[#C84B28] transition-colors cursor-pointer"
                      >
                        Clear Search
                      </button>
                    ) : (
                      <span className="text-[10px] font-mono uppercase tracking-wider px-2.5 py-1 rounded-full bg-white border border-stone-200 text-stone-500">
                        Live Repository • 0 Files Registered
                      </span>
                    )}
                  </div>
                </div>
              </div>
            )}
          </motion.div>
        );
      })()}

      {/* ============================================================ */}
      {/* 4. NOTICE BOARD */}
      {/* ============================================================ */}
      {activeTab === 'announcements' && (
        <motion.div 
          initial={{ opacity: 0, y: 12 }}
          animate={{ opacity: 1, y: 0 }}
          className="bg-white rounded-3xl p-6 sm:p-8 card-elevation border border-stone-200 space-y-6"
        >
          <div className="border-b border-stone-100 pb-4">
            <h3 className="text-base font-bold text-[#111827] tracking-tight">Department Official Notice Board</h3>
            <p className="text-xs text-[#4B5563]">Official circulars published live by HOD and faculty</p>
          </div>

          {announcements && announcements.length > 0 ? (
            <div className="space-y-4">
              {announcements.map((a) => (
                <div key={a.id} className="p-5 rounded-2xl bg-[#F8F9FA] border border-stone-200 space-y-2">
                  <div className="flex items-center justify-between">
                    <span className="text-[10px] font-bold px-2.5 py-0.5 rounded-full uppercase tracking-wider bg-[#F4EFEA] text-[#111827] border border-stone-200">
                      {a.category} • {a.urgency}
                    </span>
                    <span className="text-[11px] text-[#4B5563]">Official Notice</span>
                  </div>
                  <h4 className="font-bold text-sm text-[#111827]">{a.title}</h4>
                  <p className="text-xs text-[#4B5563] leading-relaxed">{a.content}</p>
                  <div className="text-[11px] text-[#4B5563] font-medium pt-1">
                    Issued by: {a.authorName}
                  </div>
                </div>
              ))}
            </div>
          ) : (
            <div className="p-8 text-center bg-[#F8F9FA] rounded-2xl border border-stone-200 text-[#4B5563] text-xs">
              No notices or circulars currently active on the departmental board.
            </div>
          )}
        </motion.div>
      )}

      {/* ============================================================ */}
      {/* 5. SUBMIT COURSE FEEDBACK */}
      {/* ============================================================ */}
      {activeTab === 'feedback' && (
        <motion.div 
          initial={{ opacity: 0, y: 12 }}
          animate={{ opacity: 1, y: 0 }}
          className="bg-white rounded-3xl p-6 sm:p-8 card-elevation border border-stone-200 space-y-6"
        >
          <div className="border-b border-stone-100 pb-4">
            <h3 className="text-base font-bold text-[#111827] tracking-tight">Confidential Course & Teaching Evaluation</h3>
            <p className="text-xs text-[#4B5563]">
              Strictly bound to the specific instructor and course. Regular faculty can only see their own feedback; HOD has department-wide audit access.
            </p>
          </div>

          {fbSubmitted ? (
            <motion.div 
              initial={{ scale: 0.95, opacity: 0 }}
              animate={{ scale: 1, opacity: 1 }}
              className="p-6 rounded-2xl bg-[#F4EFEA] border border-[#EADBCE] text-[#111827] space-y-2 text-center"
            >
              <CheckCircle2 className="w-8 h-8 text-[#D95D39] mx-auto" />
              <h4 className="font-bold text-base">Feedback Successfully Recorded!</h4>
              <p className="text-xs text-[#4B5563]">
                Thank you for your valuable feedback for <strong>{fbFaculty} ({fbCourse})</strong>. It has been securely routed in compliance with SDMCET academic evaluation norms.
              </p>
            </motion.div>
          ) : (
            <form onSubmit={handleFeedbackSubmit} className="space-y-5 max-w-xl">
              {fbError && (
                <div className="p-3.5 rounded-2xl bg-red-50 border border-red-200 text-red-700 text-xs flex items-center space-x-2">
                  <AlertCircle className="w-4 h-4 text-red-600 shrink-0" />
                  <span className="font-medium">{fbError}</span>
                </div>
              )}
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div>
                  <label className="block text-xs font-semibold text-[#111827] mb-1.5">Select Course</label>
                  <select
                    value={fbCourse}
                    onChange={(e) => handleCourseChange(e.target.value)}
                    className="w-full px-3 py-2 rounded-xl border border-stone-200 text-xs text-[#111827] focus:outline-none focus:ring-2 focus:ring-[#D95D39]/20 focus:border-[#D95D39] bg-white shadow-2xs"
                  >
                    <option value="22UISE521">22UISE521 - Advanced Data Structures (ADS)</option>
                    <option value="22UISE522">22UISE522 - Human-Computer Interaction (HCI)</option>
                    <option value="22UISC500">22UISC500 - Project Management and Economics</option>
                    <option value="22UISC501">22UISC501 - Programming with Java</option>
                    <option value="22UISC502">22UISC502 - Database Management System</option>
                    <option value="22UISL503">22UISL503 - DBMS Laboratory (Dr. Pushpalatha S. Nikkam)</option>
                    <option value="22UISL504">22UISL504 - Java Laboratory (Prof. Pratibha A. Nadiger)</option>
                    <option value="22URMK506">22URMK506 - Research Methodology and IPR (Dr. Sachidanand S. Joshi)</option>
                    <option value="22UESK507">22UESK507 - Environmental Studies (Prof. Tanweer Ahmed)</option>
                  </select>
                </div>

                <div>
                  <label className="block text-xs font-semibold text-[#111827] mb-1.5">Assigned Instructor</label>
                  <input
                    type="text"
                    value={fbFaculty}
                    readOnly
                    className="w-full px-3 py-2 rounded-xl border border-stone-200 text-xs font-semibold text-[#111827] bg-[#F4EFEA] cursor-not-allowed"
                  />
                </div>
              </div>

              {/* Star Ratings */}
              <div className="space-y-4 pt-2">
                <div>
                  <label className="block text-xs font-semibold text-[#111827] mb-1">
                    1. Course Content & Syllabus Coverage ({contentRating} / 5)
                  </label>
                  <div className="flex space-x-1">
                    {[1, 2, 3, 4, 5].map((star) => (
                      <button
                        key={star}
                        type="button"
                        onClick={() => setContentRating(star)}
                        className={`p-1.5 rounded-lg transition-colors ${
                          star <= contentRating ? 'text-[#D95D39]' : 'text-stone-300'
                        }`}
                      >
                        <Star className="w-5 h-5 fill-current" />
                      </button>
                    ))}
                  </div>
                </div>

                <div>
                  <label className="block text-xs font-semibold text-[#111827] mb-1">
                    2. Clarity of Lecture Delivery & Subject Depth ({deliveryRating} / 5)
                  </label>
                  <div className="flex space-x-1">
                    {[1, 2, 3, 4, 5].map((star) => (
                      <button
                        key={star}
                        type="button"
                        onClick={() => setDeliveryRating(star)}
                        className={`p-1.5 rounded-lg transition-colors ${
                          star <= deliveryRating ? 'text-[#D95D39]' : 'text-stone-300'
                        }`}
                      >
                        <Star className="w-5 h-5 fill-current" />
                      </button>
                    ))}
                  </div>
                </div>

                <div>
                  <label className="block text-xs font-semibold text-[#111827] mb-1">
                    3. Practical Laboratory Support & Problem Solving ({labRating} / 5)
                  </label>
                  <div className="flex space-x-1">
                    {[1, 2, 3, 4, 5].map((star) => (
                      <button
                        key={star}
                        type="button"
                        onClick={() => setLabRating(star)}
                        className={`p-1.5 rounded-lg transition-colors ${
                          star <= labRating ? 'text-[#D95D39]' : 'text-stone-300'
                        }`}
                      >
                        <Star className="w-5 h-5 fill-current" />
                      </button>
                    ))}
                  </div>
                </div>
              </div>

              <div>
                <label className="block text-xs font-semibold text-[#111827] mb-1.5">
                  Constructive Comments for {fbFaculty}
                </label>
                <textarea
                  rows={3}
                  value={comments}
                  onChange={(e) => setComments(e.target.value)}
                  placeholder="Share feedback on module coverage, programming sessions, or assignments..."
                  className="w-full px-3.5 py-2.5 rounded-xl border border-stone-200 text-xs text-[#111827] focus:outline-none focus:ring-2 focus:ring-[#D95D39]/20 focus:border-[#D95D39] bg-white shadow-2xs"
                  required
                />
              </div>

              <div className="pt-2">
                <motion.button
                  whileHover={{ scale: 1.02 }}
                  whileTap={{ scale: 0.98 }}
                  type="submit"
                  className="bg-[#D95D39] hover:bg-[#C84B28] text-white font-semibold text-xs px-6 py-2.5 rounded-xl transition-all shadow-sm flex items-center space-x-2"
                >
                  <Send className="w-4 h-4 text-white" />
                  <span>Submit Confidential Evaluation</span>
                </motion.button>
              </div>
            </form>
          )}
        </motion.div>
      )}
    </div>
  );
}
