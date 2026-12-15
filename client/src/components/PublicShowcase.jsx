import React, { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { 
  Building2, 
  Award, 
  Target, 
  Users, 
  BookOpen, 
  Download, 
  Phone, 
  Mail, 
  Clock, 
  CheckCircle2, 
  ChevronRight, 
  Search, 
  Briefcase, 
  GraduationCap, 
  Sparkles, 
  ShieldCheck, 
  ArrowRight,
  X,
  Copy,
  Check,
  Cpu,
  Handshake,
  HeartHandshake,
  MapPin,
  TrendingUp,
  BarChart3,
  ExternalLink,
  FileText,
  Calendar
} from 'lucide-react';
import { resolveBackendUrl } from '../services/api';
import { 
  DEPARTMENT_INFO, 
  VISION_MISSION, 
  PEOS, 
  POS, 
  PSOS, 
  REAL_FACULTY, 
  SYLLABUS_DATA,
  SYLLABUS_PDF_ARCHIVE,
  TIMETABLES,
  COLLEGE_PLACEMENT_STATS,
  ISE_PLACEMENT_OFFERS,
  ISE_PLACED_STUDENTS,
  PROMINENT_RECRUITERS
} from '../data/sdmcetData';

export default function PublicShowcase({ activeTab, setActiveTab, onOpenLogin, announcements = [] }) {
  const [facultySearch, setFacultySearch] = useState('');
  const [facultyRoleFilter, setFacultyRoleFilter] = useState('All');
  const [selectedFaculty, setSelectedFaculty] = useState(null);
  const [copiedEmail, setCopiedEmail] = useState(null);
  const [syllabusYear, setSyllabusYear] = useState('III Year (Sem 5 & 6)');
  const [showSyllabusModal, setShowSyllabusModal] = useState(false);
  const [modalAcademicYear, setModalAcademicYear] = useState('2026-27');
  const [modalStudyYear, setModalStudyYear] = useState('III Year (Sem 5 & 6)');
  const [poFilter, setPoFilter] = useState('all');
  const [poSearch, setPoSearch] = useState('');
  const [placementYearFilter, setPlacementYearFilter] = useState('all');
  const [placementSearch, setPlacementSearch] = useState('');

  useEffect(() => {
    if (!showSyllabusModal) return;
    const handleKeyDown = (e) => {
      if (e.key === 'Escape') setShowSyllabusModal(false);
    };
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [showSyllabusModal]);

  const openSyllabusModal = (initialStudyYear) => {
    if (initialStudyYear) setModalStudyYear(initialStudyYear);
    setShowSyllabusModal(true);
  };

  // Copy email helper
  const handleCopyEmail = (email) => {
    navigator.clipboard.writeText(email);
    setCopiedEmail(email);
    setTimeout(() => setCopiedEmail(null), 2200);
  };

  // Filter faculty by search query and role
  const filteredFaculty = REAL_FACULTY.filter(f => {
    const matchesSearch = 
      f.name.toLowerCase().includes(facultySearch.toLowerCase()) ||
      f.specialization.toLowerCase().includes(facultySearch.toLowerCase()) ||
      f.designation.toLowerCase().includes(facultySearch.toLowerCase()) ||
      f.expertise.toLowerCase().includes(facultySearch.toLowerCase());
    
    if (facultyRoleFilter === 'All') return matchesSearch;
    if (facultyRoleFilter === 'Professors') return matchesSearch && f.designation.includes('Professor') && !f.designation.includes('Assistant');
    if (facultyRoleFilter === 'Assistant') return matchesSearch && f.designation.includes('Assistant Professor');
    return matchesSearch;
  });

  // Filter POs
  const filteredPOs = POS.filter(p => 
    p.code.toLowerCase().includes(poSearch.toLowerCase()) ||
    p.title.toLowerCase().includes(poSearch.toLowerCase()) ||
    p.description.toLowerCase().includes(poSearch.toLowerCase())
  );

  return (
    <div className="space-y-12">

      {/* ============================================================ */}
      {/* 1. OVERVIEW SECTION */}
      {/* ============================================================ */}
      {activeTab === 'overview' && (
        <motion.div 
          initial={{ opacity: 0, y: 16 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.45 }}
          className="space-y-12"
        >
          {/* Asymmetric Hero Banner */}
          <section className="relative overflow-hidden rounded-3xl bg-[#111827] text-white p-8 sm:p-12 lg:p-14 border border-stone-800 shadow-xl">
            {/* Ambient Lighting Mesh (Warm Terracotta) */}
            <div className="absolute top-0 right-0 -mt-16 -mr-16 w-96 h-96 bg-[#D95D39]/15 rounded-full blur-3xl pointer-events-none" />
            <div className="absolute bottom-0 left-1/4 -mb-20 w-80 h-80 bg-white/5 rounded-full blur-3xl pointer-events-none" />

            <div className="relative z-10 max-w-4xl space-y-6">
              
              {/* Relocated Institutional Accreditation & Meta Badges */}
              <div className="flex flex-wrap items-center gap-2.5">
                <motion.div 
                  initial={{ opacity: 0, x: -16 }}
                  animate={{ opacity: 1, x: 0 }}
                  transition={{ delay: 0.1 }}
                  className="inline-flex items-center space-x-2.5 bg-white/10 border border-white/15 px-3.5 py-1.5 rounded-full text-xs font-semibold text-stone-200 backdrop-blur-xs shadow-inner"
                >
                  <span className="flex h-2 w-2 relative">
                    <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-[#D95D39] opacity-75"></span>
                    <span className="relative inline-flex rounded-full h-2 w-2 bg-[#D95D39]"></span>
                  </span>
                  <span className="text-[#D95D39] font-bold">SDMCET Dharwad</span>
                  <span className="text-stone-500">•</span>
                  <span>NBA Tier-1 & NAAC 'A' Grade</span>
                  <span className="text-stone-500">•</span>
                  <span className="text-stone-200">Autonomous VTU</span>
                </motion.div>

                <div className="hidden sm:inline-flex items-center space-x-2 bg-white/5 border border-white/10 px-3 py-1 rounded-full text-[11px] font-medium text-stone-300">
                  <MapPin className="w-3 h-3 text-[#D95D39]" />
                  <span>Dhavalagiri, Dharwad - 580002</span>
                </div>
              </div>

              {/* Headline */}
              <motion.h1 
                initial={{ opacity: 0, y: 12 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.15 }}
                className="text-3xl sm:text-5xl lg:text-6xl font-extrabold tracking-tight text-white leading-[1.12]"
              >
                Engineering the Future of <br className="hidden sm:inline" />
                <span className="text-white">
                  Information & Intelligent Systems
                </span>
              </motion.h1>

              <motion.p 
                initial={{ opacity: 0, y: 12 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.2 }}
                className="text-sm sm:text-base text-stone-300 leading-relaxed max-w-2xl font-normal"
              >
                Welcome to the Department of Information Science & Engineering at SDM College of Engineering & Technology. Established in 2000, we deliver an outcome-driven computing curriculum spanning Artificial Intelligence, Cloud Architectures, Distributed Systems, and Cyber Defense.
              </motion.p>
              
              {/* Institutional Credentials Strip */}
              <motion.div 
                initial={{ opacity: 0 }}
                animate={{ opacity: 1 }}
                transition={{ delay: 0.22 }}
                className="text-xs text-stone-400 flex flex-wrap items-center gap-x-3 gap-y-1 pt-1 font-medium"
              >
                <span>Autonomous Institution Affiliated to VTU, Belagavi</span>
                <span className="text-stone-600">•</span>
                <span>Approved by AICTE, New Delhi</span>
                <span className="text-stone-600">•</span>
                <span className="text-stone-200 font-semibold">Annual B.E. Intake: 60</span>
              </motion.div>

              {/* Interactive CTAs */}
              <motion.div 
                initial={{ opacity: 0, y: 12 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.25 }}
                className="flex flex-wrap items-center gap-3.5 pt-2"
              >
                <motion.button
                  whileHover={{ scale: 1.02 }}
                  whileTap={{ scale: 0.98 }}
                  onClick={() => setActiveTab('faculty')}
                  className="bg-[#D95D39] hover:bg-[#C84B28] text-white text-xs font-semibold px-5 py-3 rounded-xl transition-all shadow-sm flex items-center space-x-2"
                >
                  <Users className="w-4 h-4 text-white" />
                  <span>Meet Our 11 Faculty</span>
                </motion.button>

                <motion.button
                  whileHover={{ scale: 1.02 }}
                  whileTap={{ scale: 0.98 }}
                  onClick={() => setActiveTab('syllabus')}
                  className="bg-white/10 hover:bg-white/15 text-white text-xs font-semibold px-5 py-3 rounded-xl transition-all border border-white/15 flex items-center space-x-2 backdrop-blur-xs"
                >
                  <BookOpen className="w-4 h-4 text-stone-300" />
                  <span>Curriculum & 2026-27 Scheme</span>
                </motion.button>

                <motion.button
                  whileHover={{ scale: 1.02 }}
                  whileTap={{ scale: 0.98 }}
                  onClick={onOpenLogin}
                  className="bg-[#F4EFEA] hover:bg-[#EADBCE] text-[#111827] text-xs font-semibold px-5 py-3 rounded-xl transition-all shadow-sm flex items-center space-x-2 border border-[#EADBCE]"
                >
                  <span>Student & Faculty Portal</span>
                  <ArrowRight className="w-4 h-4 text-[#D95D39]" />
                </motion.button>
              </motion.div>
            </div>

            {/* Department at a Glance - Frosted Bento Row */}
            <div className="mt-12 pt-8 border-t border-stone-800 grid grid-cols-2 sm:grid-cols-4 gap-4 sm:gap-6 text-stone-300">
              <motion.div 
                whileHover={{ y: -2 }}
                className="p-3.5 rounded-2xl bg-white/5 border border-white/10 backdrop-blur-xs"
              >
                <div className="text-2xl sm:text-3xl font-extrabold text-white tracking-tight">60</div>
                <div className="text-xs font-medium text-stone-300 mt-0.5">Annual B.E. Intake</div>
                <div className="text-[10px] text-stone-400 mt-0.5">AICTE & VTU Sanctioned</div>
              </motion.div>

              <motion.div 
                whileHover={{ y: -2 }}
                className="p-3.5 rounded-2xl bg-white/5 border border-white/10 backdrop-blur-xs"
              >
                <div className="text-2xl sm:text-3xl font-extrabold text-white tracking-tight">11</div>
                <div className="text-xs font-medium text-stone-300 mt-0.5">Distinguished Faculty</div>
                <div className="text-[10px] text-stone-400 mt-0.5">Ph.D. & M.Tech Specialists</div>
              </motion.div>

              <motion.div 
                whileHover={{ y: -2 }}
                className="p-3.5 rounded-2xl bg-white/5 border border-white/10 backdrop-blur-xs"
              >
                <div className="text-2xl sm:text-3xl font-extrabold text-white tracking-tight">2000</div>
                <div className="text-xs font-medium text-stone-300 mt-0.5">Year Established</div>
                <div className="text-[10px] text-stone-400 mt-0.5">25+ Years of Excellence</div>
              </motion.div>

              <motion.div 
                whileHover={{ y: -2 }}
                className="p-3.5 rounded-2xl bg-white/5 border border-white/10 backdrop-blur-xs"
              >
                <div className="text-2xl sm:text-3xl font-extrabold text-white tracking-tight">Tier-1</div>
                <div className="text-xs font-medium text-stone-300 mt-0.5">NBA Accredited</div>
                <div className="text-[10px] text-stone-400 mt-0.5">Washington Accord Status</div>
              </motion.div>
            </div>
          </section>

          {/* Department at a Glance Bento Grid */}
          <section className="space-y-4">
            <div className="flex items-center justify-between">
              <div>
                <h2 className="text-lg font-bold text-[#111827] tracking-tight flex items-center space-x-2">
                  <Sparkles className="w-4 h-4 text-[#D95D39]" />
                  <span>Department at a Glance</span>
                </h2>
                <p className="text-xs text-[#4B5563]">Core academic highlights, infrastructure, and institutional achievements</p>
              </div>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              <motion.div 
                whileHover={{ y: -3 }}
                className="bg-white p-5 rounded-2xl border border-stone-200 card-elevation card-elevation-hover flex flex-col justify-between"
              >
                <div className="space-y-2">
                  <div className="w-9 h-9 rounded-xl bg-[#F4EFEA] border border-stone-200 flex items-center justify-center text-[#111827]">
                    <ShieldCheck className="w-5 h-5 text-[#D95D39]" />
                  </div>
                  <h3 className="font-bold text-sm text-[#111827]">NBA Accredited Autonomous</h3>
                  <p className="text-xs text-[#4B5563] leading-relaxed">
                    Outcome-based curriculum regularly updated in consultation with industry leaders and VTU academic senate.
                  </p>
                </div>
                <div className="pt-3 border-t border-stone-100 text-[11px] font-semibold text-[#111827] flex items-center justify-between">
                  <span>Tier-1 Status</span>
                  <CheckCircle2 className="w-3.5 h-3.5 text-[#D95D39]" />
                </div>
              </motion.div>

              <motion.div 
                whileHover={{ y: -3 }}
                className="bg-white p-5 rounded-2xl border border-stone-200 card-elevation card-elevation-hover flex flex-col justify-between"
              >
                <div className="space-y-2">
                  <div className="w-9 h-9 rounded-xl bg-[#F4EFEA] border border-stone-200 flex items-center justify-center text-[#111827]">
                    <Briefcase className="w-5 h-5 text-[#D95D39]" />
                  </div>
                  <h3 className="font-bold text-sm text-[#111827]">Career & Placement Track</h3>
                  <p className="text-xs text-[#4B5563] leading-relaxed">
                    Dedicated placement training, campus recruitment by top product and IT firms, internships, and hackathon incubation.
                  </p>
                </div>
                <div className="pt-3 border-t border-stone-100 text-[11px] font-semibold text-[#111827] flex items-center justify-between">
                  <span>Top Recruiters</span>
                  <Award className="w-3.5 h-3.5 text-[#D95D39]" />
                </div>
              </motion.div>

              <motion.div 
                whileHover={{ y: -3 }}
                className="bg-white p-5 rounded-2xl border border-stone-200 card-elevation card-elevation-hover flex flex-col justify-between"
              >
                <div className="space-y-2">
                  <div className="w-9 h-9 rounded-xl bg-[#F4EFEA] border border-stone-200 flex items-center justify-center text-[#111827]">
                    <GraduationCap className="w-5 h-5 text-[#D95D39]" />
                  </div>
                  <h3 className="font-bold text-sm text-[#111827]">Research & Innovations</h3>
                  <p className="text-xs text-[#4B5563] leading-relaxed">
                    Faculty publications in Scopus/IEEE indexed journals, student patent filings, and technical club 'Pratibha'.
                  </p>
                </div>
                <div className="pt-3 border-t border-stone-100 text-[11px] font-semibold text-[#111827] flex items-center justify-between">
                  <span>Scopus & IEEE</span>
                  <CheckCircle2 className="w-3.5 h-3.5 text-[#D95D39]" />
                </div>
              </motion.div>
            </div>
          </section>

          {/* Announcements & Circulars Feed */}
          {announcements && announcements.length > 0 && (
            <motion.section 
              initial={{ opacity: 0, y: 12 }}
              animate={{ opacity: 1, y: 0 }}
              className="space-y-4"
            >
              <div className="flex items-center justify-between">
                <div className="flex items-center space-x-2">
                  <span className="w-2.5 h-2.5 rounded-full bg-[#D95D39] animate-pulse"></span>
                  <h2 className="text-lg font-bold text-[#111827] tracking-tight">
                    Official Department Circulars & Notices
                  </h2>
                </div>
                <span className="text-xs text-[#4B5563] font-medium">Live Campus Announcements</span>
              </div>

              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                {announcements.map((item) => (
                  <motion.div 
                    key={item.id}
                    whileHover={{ y: -2 }}
                    className="bg-white rounded-2xl p-5 border border-stone-200 card-elevation hover:border-[#D95D39]/40 transition-all flex flex-col justify-between"
                  >
                    <div className="space-y-2.5">
                      <div className="flex items-center justify-between">
                        <span className={`text-[10px] font-bold px-2.5 py-0.5 rounded-full uppercase tracking-wider ${
                          item.urgency === 'Urgent' 
                            ? 'bg-[#F4EFEA] text-[#C84B28] border border-[#EADBCE]' 
                            : 'bg-[#F4EFEA] text-[#111827] border border-stone-200'
                        }`}>
                          {item.category} • {item.urgency}
                        </span>
                        <span className="text-[11px] text-[#4B5563] flex items-center space-x-1">
                          <Clock className="w-3 h-3 text-[#4B5563]" />
                          <span>{item.createdAt ? new Date(item.createdAt).toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' }) : 'Official'}</span>
                        </span>
                      </div>

                      <h3 className="font-bold text-sm text-[#111827] leading-snug">
                        {item.title}
                      </h3>
                      <p className="text-xs text-[#4B5563] leading-relaxed line-clamp-2">
                        {item.content}
                      </p>
                    </div>

                    <div className="pt-3 mt-3 border-t border-stone-100 flex items-center justify-between text-xs">
                      <span className="text-[#4B5563] font-medium text-[11px]">
                        Issued by: <strong className="text-[#111827]">{item.authorName}</strong>
                      </span>
                      {item.attachmentUrl && (
                        <a
                          href={resolveBackendUrl(item.attachmentUrl)}
                          target="_blank"
                          rel="noreferrer"
                          className="text-[#D95D39] hover:text-[#C84B28] font-semibold flex items-center space-x-1 text-xs"
                        >
                          <Download className="w-3.5 h-3.5" />
                          <span>Download Circular</span>
                        </a>
                      )}
                    </div>
                  </motion.div>
                ))}
              </div>
            </motion.section>
          )}

          {/* HOD Message Card */}
          <section className="bg-white rounded-3xl p-6 sm:p-8 card-elevation border border-stone-200 flex flex-col md:flex-row items-center gap-6 sm:gap-8 relative overflow-hidden">
            <div className="absolute top-0 right-0 w-64 h-64 bg-[#D95D39]/5 rounded-full blur-2xl pointer-events-none" />

            <div className="relative group shrink-0">
              <div className="w-32 h-32 sm:w-40 sm:h-40 rounded-3xl overflow-hidden border-2 border-stone-300 shadow-md bg-[#F8F9FA]">
                <img 
                  src="https://sdmcet.ac.in/wp-content/themes/SDMCET-theme/img/faculty/ise-ug/jagadeesh-pujari.jpg" 
                  alt="Dr. Jagadeesh Pujari"
                  className="w-full h-full object-cover object-top group-hover:scale-105 transition-transform duration-500"
                  onError={(e) => {
                    e.target.src = "https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&q=80&w=300";
                  }}
                />
              </div>
              <div className="absolute -bottom-2 -right-2 bg-[#111827] text-[#D95D39] p-1.5 rounded-xl shadow-md border border-white">
                <ShieldCheck className="w-4 h-4" />
              </div>
            </div>

            <div className="space-y-3 text-center md:text-left">
              <div className="inline-flex items-center space-x-1.5 bg-[#F4EFEA] text-[#111827] border border-[#EADBCE] px-3 py-1 rounded-full text-[11px] font-bold uppercase tracking-wider">
                <Sparkles className="w-3 h-3 text-[#D95D39]" />
                <span>Message from the Head of Department</span>
              </div>
              <h2 className="text-xl sm:text-2xl font-bold text-[#111827] tracking-tight">
                Welcome to Information Science & Engineering
              </h2>
              <blockquote className="text-xs sm:text-sm text-[#4B5563] leading-relaxed italic border-l-2 border-[#D95D39]/40 pl-3 md:pl-4 my-2 text-left">
                "Our department provides highly dedicated faculty, strong academic mentoring, and an outcome-based autonomous curriculum designed to bridge the gap between classroom theory and industry innovations. We nurture holistic personality development through hackathons, technical clubs, and real-world research."
              </blockquote>
              <div className="pt-2">
                <div className="font-bold text-sm text-[#111827]">Dr. Jagadeesh Pujari</div>
                <div className="text-xs text-[#4B5563] font-medium">B.E., M.S, Ph D</div>
                <div className="text-xs text-[#C84B28] font-semibold mt-0.5">Professor & Head of Department, ISE • SDMCET Dharwad</div>
              </div>
            </div>
          </section>
        </motion.div>
      )}

      {/* ============================================================ */}
      {/* 2. VISION & MISSION SECTION */}
      {/* ============================================================ */}
      {activeTab === 'vision-mission' && (
        <motion.div 
          initial={{ opacity: 0, y: 16 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.45 }}
          className="space-y-10"
        >
          <div className="border-b border-stone-200 pb-4">
            <h2 className="text-2xl sm:text-3xl font-extrabold text-[#111827] tracking-tight">Departmental Vision & Mission</h2>
            <p className="text-xs sm:text-sm text-[#4B5563] mt-1">Official statements of SDMCET Information Science & Engineering (NBA Tier-1 Aligned)</p>
          </div>

          {/* Vision Card */}
          <div className="relative overflow-hidden bg-[#111827] rounded-3xl p-8 sm:p-12 text-white shadow-xl border border-stone-800">
            <div className="absolute top-0 right-0 w-80 h-80 bg-[#D95D39]/15 rounded-full blur-3xl pointer-events-none" />
            <div className="relative z-10 space-y-4 max-w-4xl">
              <div className="inline-flex items-center space-x-2 bg-white/10 border border-white/15 px-3.5 py-1.5 rounded-full text-xs font-bold text-[#D95D39] uppercase tracking-widest">
                <Target className="w-4 h-4 text-[#D95D39]" />
                <span>Our Vision</span>
              </div>
              <p className="text-xl sm:text-2xl lg:text-3xl font-semibold leading-relaxed text-stone-100 font-serif italic">
                "{VISION_MISSION.vision}"
              </p>
              <div className="text-xs text-stone-300 font-medium pt-2">
                Department of Information Science & Engineering • SDMCET Dharwad
              </div>
            </div>
          </div>

          {/* Mission Statements Bento Grid */}
          <div className="space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-base font-bold text-[#111827] flex items-center space-x-2">
                <Sparkles className="w-4 h-4 text-[#D95D39]" />
                <span>Mission Statements (M1 - M5)</span>
              </h3>
              <span className="text-xs text-[#4B5563]">Core Academic Pillars</span>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
              {VISION_MISSION.mission.map((m, idx) => {
                const icons = [BookOpen, Sparkles, Cpu, Handshake, HeartHandshake];
                const IconComponent = icons[idx % icons.length];
                return (
                  <motion.div 
                    key={m.id}
                    whileHover={{ y: -3 }}
                    className="bg-white rounded-2xl p-6 border border-stone-200 card-elevation card-elevation-hover flex flex-col justify-between"
                  >
                    <div className="space-y-3">
                      <div className="flex items-center justify-between">
                        <div className="w-9 h-9 rounded-xl bg-[#F4EFEA] text-[#111827] font-extrabold flex items-center justify-center text-xs border border-stone-200">
                          M{m.id}
                        </div>
                        <IconComponent className="w-5 h-5 text-[#D95D39]" />
                      </div>
                      <h4 className="font-bold text-sm text-[#111827]">{m.title}</h4>
                      <p className="text-xs text-[#4B5563] leading-relaxed">{m.description}</p>
                    </div>
                    <div className="pt-4 mt-4 border-t border-stone-100 text-[11px] font-semibold text-[#111827] flex items-center space-x-1">
                      <span>SDMCET Strategic Goal</span>
                      <ChevronRight className="w-3 h-3 text-[#4B5563]" />
                    </div>
                  </motion.div>
                );
              })}
            </div>
          </div>
        </motion.div>
      )}

      {/* ============================================================ */}
      {/* 3. PEOS, POS & PSOS SECTION */}
      {/* ============================================================ */}
      {activeTab === 'peos-pos' && (
        <motion.div 
          initial={{ opacity: 0, y: 16 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.45 }}
          className="space-y-10"
        >
          <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 border-b border-stone-200 pb-4">
            <div>
              <h2 className="text-2xl sm:text-3xl font-extrabold text-[#111827] tracking-tight">Programme Objectives & Outcomes</h2>
              <p className="text-xs sm:text-sm text-[#4B5563] mt-1">Outcome-Based Education (OBE) framework compliant with NBA Tier-1 accreditation</p>
            </div>
            
            {/* Filter Pills */}
            <div className="flex items-center space-x-2">
              {['all', 'peo', 'pso', 'po'].map((tab) => (
                <button
                  key={tab}
                  onClick={() => setPoFilter(tab)}
                  className={`px-3 py-1.5 rounded-xl text-xs font-semibold uppercase tracking-wider transition-all ${
                    poFilter === tab
                      ? 'bg-[#D95D39] text-white shadow-xs'
                      : 'bg-white text-[#4B5563] hover:bg-[#F4EFEA] border border-stone-200'
                  }`}
                >
                  {tab === 'all' ? 'All' : tab.toUpperCase() + 's'}
                </button>
              ))}
            </div>
          </div>

          {/* PEOs */}
          {(poFilter === 'all' || poFilter === 'peo') && (
            <div className="space-y-4">
              <h3 className="text-base font-bold text-[#111827] flex items-center space-x-2">
                <Award className="w-4 h-4 text-[#D95D39]" />
                <span>Programme Educational Objectives (PEOs)</span>
              </h3>

              <div className="grid grid-cols-1 md:grid-cols-3 gap-5">
                {PEOS.map((peo) => (
                  <motion.div 
                    key={peo.code} 
                    whileHover={{ y: -3 }}
                    className="bg-white rounded-2xl p-6 border border-stone-200 card-elevation card-elevation-hover space-y-3"
                  >
                    <span className="text-xs font-bold text-[#111827] bg-[#F4EFEA] border border-stone-200 px-3 py-1 rounded-full inline-block">
                      {peo.code}
                    </span>
                    <h4 className="font-bold text-sm text-[#111827]">{peo.title}</h4>
                    <p className="text-xs text-[#4B5563] leading-relaxed">{peo.description}</p>
                  </motion.div>
                ))}
              </div>
            </div>
          )}

          {/* PSOs */}
          {(poFilter === 'all' || poFilter === 'pso') && (
            <div className="space-y-4">
              <h3 className="text-base font-bold text-[#111827] flex items-center space-x-2">
                <ShieldCheck className="w-4 h-4 text-[#D95D39]" />
                <span>Programme Specific Outcomes (PSOs)</span>
              </h3>

              <div className="grid grid-cols-1 md:grid-cols-3 gap-5">
                {PSOS.map((pso) => (
                  <motion.div 
                    key={pso.code} 
                    whileHover={{ y: -3 }}
                    className="bg-white rounded-2xl p-6 border border-stone-200 card-elevation card-elevation-hover space-y-3"
                  >
                    <span className="text-xs font-bold text-[#111827] bg-[#F4EFEA] border border-stone-200 px-3 py-1 rounded-full inline-block">
                      {pso.code}
                    </span>
                    <h4 className="font-bold text-sm text-[#111827]">{pso.title}</h4>
                    <p className="text-xs text-[#4B5563] leading-relaxed">{pso.description}</p>
                  </motion.div>
                ))}
              </div>
            </div>
          )}

          {/* POs (1 to 12) */}
          {(poFilter === 'all' || poFilter === 'po') && (
            <div className="space-y-4">
              <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
                <h3 className="text-base font-bold text-[#111827] flex items-center space-x-2">
                  <CheckCircle2 className="w-4 h-4 text-[#D95D39]" />
                  <span>Programme Outcomes (POs: PO-1 to PO-12)</span>
                </h3>

                <div className="relative w-full sm:w-64">
                  <Search className="w-3.5 h-3.5 text-stone-400 absolute left-3 top-1/2 -translate-y-1/2" />
                  <input
                    type="text"
                    value={poSearch}
                    onChange={(e) => setPoSearch(e.target.value)}
                    placeholder="Search outcomes..."
                    className="w-full pl-8 pr-3 py-1.5 rounded-xl border border-stone-200 text-xs text-[#111827] focus:outline-none focus:ring-2 focus:ring-[#D95D39]/20 focus:border-[#D95D39] bg-white"
                  />
                </div>
              </div>

              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                {filteredPOs.map((po) => (
                  <motion.div 
                    key={po.code} 
                    whileHover={{ y: -2 }}
                    className="bg-white rounded-2xl p-4 sm:p-5 border border-stone-200 card-elevation hover:border-[#D95D39]/40 transition-all flex items-start space-x-3.5"
                  >
                    <span className="font-mono text-xs font-bold text-[#111827] bg-[#F4EFEA] border border-stone-200 px-2.5 py-1 rounded-lg shrink-0">
                      {po.code}
                    </span>
                    <div className="space-y-1">
                      <h4 className="font-bold text-xs sm:text-sm text-[#111827]">{po.title}</h4>
                      <p className="text-xs text-[#4B5563] leading-relaxed">{po.description}</p>
                    </div>
                  </motion.div>
                ))}
              </div>
            </div>
          )}
        </motion.div>
      )}

      {/* ============================================================ */}
      {/* 4. REAL FACULTY DIRECTORY */}
      {/* ============================================================ */}
      {activeTab === 'faculty' && (
        <motion.div 
          initial={{ opacity: 0, y: 16 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.45 }}
          className="space-y-8"
        >
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-stone-200 pb-4">
            <div>
              <h2 className="text-2xl sm:text-3xl font-extrabold text-[#111827] tracking-tight">Faculty Directory</h2>
              <p className="text-xs sm:text-sm text-[#4B5563] mt-1">
                Distinguished Academic Scholars & Researchers • Department of Information Science & Engineering, SDMCET Dharwad
              </p>
            </div>

            <div className="flex flex-col sm:flex-row items-stretch sm:items-center gap-2.5">
              {/* Role Filter Chips */}
              <div className="flex space-x-1.5 bg-[#F8F9FA] p-1 rounded-xl border border-stone-200">
                {['All', 'Professors', 'Assistant'].map((role) => (
                  <button
                    key={role}
                    onClick={() => setFacultyRoleFilter(role)}
                    className={`px-3 py-1 rounded-lg text-xs font-semibold transition-all ${
                      facultyRoleFilter === role
                        ? 'bg-[#D95D39] text-white shadow-xs'
                        : 'text-[#4B5563] hover:text-[#111827]'
                    }`}
                  >
                    {role}
                  </button>
                ))}
              </div>

              {/* Faculty Search */}
              <div className="relative w-full sm:w-64">
                <Search className="w-3.5 h-3.5 text-stone-400 absolute left-3 top-1/2 -translate-y-1/2" />
                <input
                  type="text"
                  value={facultySearch}
                  onChange={(e) => setFacultySearch(e.target.value)}
                  placeholder="Search faculty by name or domain..."
                  className="w-full pl-8 pr-3 py-1.5 rounded-xl border border-stone-200 text-xs text-[#111827] focus:outline-none focus:ring-2 focus:ring-[#D95D39]/20 focus:border-[#D95D39] bg-white"
                />
              </div>
            </div>
          </div>

          {/* Faculty Card Grid */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
            {filteredFaculty.map((fac) => (
              <motion.div 
                key={fac.id}
                whileHover={{ y: -4 }}
                className="bg-white rounded-2xl overflow-hidden border border-stone-200 card-elevation card-elevation-hover flex flex-col justify-between group"
              >
                <div>
                  {/* Photo with Subtle Accent on Hover */}
                  <div className="relative h-60 bg-[#F8F9FA] overflow-hidden border-b border-stone-100">
                    <img 
                      src={fac.imageUrl} 
                      alt={fac.name}
                      className="w-full h-full object-cover object-top group-hover:scale-105 transition-transform duration-500"
                      onError={(e) => {
                        e.target.src = "https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&q=80&w=300";
                      }}
                    />
                    <div className="absolute top-3 right-3 bg-[#111827]/85 backdrop-blur-xs text-white text-[10px] font-semibold px-2.5 py-1 rounded-lg shadow-md border border-white/10">
                      {fac.experience.split('Teaching')[0]} Exp
                    </div>
                  </div>

                  {/* Faculty Details */}
                  <div className="p-5 space-y-3">
                    <div>
                      <h3 className="font-bold text-sm sm:text-base text-[#111827] leading-snug group-hover:text-[#D95D39] transition-colors">
                        {fac.name}
                      </h3>
                      <div className="text-xs font-semibold text-[#C84B28] mt-0.5">
                        {fac.designation}
                      </div>
                      <div className="text-[11px] text-[#4B5563] font-medium">
                        {fac.qualification}
                      </div>
                    </div>

                    <div className="space-y-1.5 text-xs text-[#4B5563] pt-1">
                      <div className="flex items-start space-x-2">
                        <Briefcase className="w-3.5 h-3.5 text-stone-400 shrink-0 mt-0.5" />
                        <span className="line-clamp-2 text-[11px]">{fac.specialization}</span>
                      </div>
                      <div className="flex items-center justify-between">
                        <div className="flex items-center space-x-2 truncate">
                          <Mail className="w-3.5 h-3.5 text-stone-400 shrink-0" />
                          <span className="text-[11px] truncate text-[#4B5563]">{fac.email}</span>
                        </div>
                        <button
                          onClick={() => handleCopyEmail(fac.email)}
                          title="Copy email"
                          className="text-stone-400 hover:text-[#D95D39] p-1 rounded-md transition-colors"
                        >
                          {copiedEmail === fac.email ? (
                            <Check className="w-3.5 h-3.5 text-[#D95D39]" />
                          ) : (
                            <Copy className="w-3.5 h-3.5" />
                          )}
                        </button>
                      </div>
                      <div className="flex items-center space-x-2">
                        <Building2 className="w-3.5 h-3.5 text-stone-400 shrink-0" />
                        <span className="text-[11px]">Cabin: {fac.cabin}</span>
                      </div>
                    </div>
                  </div>
                </div>

                {/* Card Action */}
                <div className="p-5 pt-0">
                  <motion.button
                    whileTap={{ scale: 0.98 }}
                    onClick={() => setSelectedFaculty(fac)}
                    className="w-full py-2.5 rounded-xl bg-[#F4EFEA] hover:bg-[#D95D39] hover:text-white text-[#111827] text-xs font-semibold transition-all border border-stone-200 flex items-center justify-center space-x-1 shadow-2xs"
                  >
                    <span>View Academic Profile</span>
                    <ChevronRight className="w-3.5 h-3.5" />
                  </motion.button>
                </div>
              </motion.div>
            ))}
          </div>

          {/* Modal for Faculty Full Academic Profile */}
          <AnimatePresence>
            {selectedFaculty && (
              <div 
                className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/60 backdrop-blur-xs"
                onClick={() => setSelectedFaculty(null)}
              >
                <motion.div 
                  initial={{ opacity: 0, scale: 0.95, y: 16 }}
                  animate={{ opacity: 1, scale: 1, y: 0 }}
                  exit={{ opacity: 0, scale: 0.95, y: 16 }}
                  transition={{ type: "spring", damping: 25, stiffness: 300 }}
                  className="bg-white rounded-3xl max-w-xl w-full shadow-2xl border border-stone-200 overflow-hidden max-h-[90vh] flex flex-col"
                  onClick={(e) => e.stopPropagation()}
                >
                  <div className="bg-[#111827] p-6 text-white relative flex items-center space-x-4">
                    <button
                      type="button"
                      onClick={() => setSelectedFaculty(null)}
                      aria-label="Close"
                      className="absolute top-4 right-4 z-20 cursor-pointer text-stone-300 hover:text-white p-2 rounded-lg hover:bg-white/10 transition-colors"
                    >
                      <X className="w-5 h-5 pointer-events-none" />
                    </button>
                    <div className="w-20 h-20 rounded-2xl overflow-hidden shrink-0 border-2 border-stone-600 bg-[#F8F9FA]">
                      <img 
                        src={selectedFaculty.imageUrl} 
                        alt={selectedFaculty.name} 
                        className="w-full h-full object-cover object-top"
                      />
                    </div>
                    <div>
                      <span className="text-[10px] font-bold text-[#D95D39] tracking-wider uppercase bg-white/10 px-2 py-0.5 rounded">
                        SDMCET ISE Faculty Profile
                      </span>
                      <h3 className="text-lg font-bold text-white mt-1">{selectedFaculty.name}</h3>
                      <p className="text-xs text-stone-300">{selectedFaculty.designation}</p>
                      <p className="text-[11px] text-stone-400">{selectedFaculty.qualification}</p>
                    </div>
                  </div>

                  <div className="p-6 overflow-y-auto space-y-4 text-xs text-[#4B5563]">
                    <div>
                      <h4 className="font-bold text-[#111827] mb-1">Academic & Professional Biography</h4>
                      <p className="leading-relaxed text-xs">{selectedFaculty.about}</p>
                    </div>

                    <div className="grid grid-cols-2 gap-3 pt-2">
                      <div className="p-3 rounded-xl bg-[#F8F9FA] border border-stone-200">
                        <span className="text-[10px] font-semibold text-stone-500 uppercase">Teaching Experience</span>
                        <p className="font-bold text-[#111827] text-xs mt-0.5">{selectedFaculty.experience}</p>
                      </div>
                      <div className="p-3 rounded-xl bg-[#F8F9FA] border border-stone-200">
                        <span className="text-[10px] font-semibold text-stone-500 uppercase">Research Contributions</span>
                        <p className="font-bold text-[#111827] text-xs mt-0.5">{selectedFaculty.publications} Indexed Papers</p>
                      </div>
                    </div>

                    <div className="space-y-2 pt-2 border-t border-stone-100">
                      <div>
                        <strong className="text-[#111827]">Area of Expertise:</strong> {selectedFaculty.expertise}
                      </div>
                      <div className="flex items-center justify-between">
                        <div>
                          <strong className="text-[#111827]">Official Email:</strong> {selectedFaculty.email}
                        </div>
                        <button
                          onClick={() => handleCopyEmail(selectedFaculty.email)}
                          className="text-xs text-[#D95D39] font-semibold hover:underline flex items-center space-x-1"
                        >
                          {copiedEmail === selectedFaculty.email ? (
                            <>
                              <Check className="w-3.5 h-3.5 text-[#D95D39]" />
                              <span>Copied!</span>
                            </>
                          ) : (
                            <>
                              <Copy className="w-3.5 h-3.5" />
                              <span>Copy</span>
                            </>
                          )}
                        </button>
                      </div>
                      <div>
                        <strong className="text-[#111827]">Department Phone:</strong> {selectedFaculty.phone}
                      </div>
                      <div>
                        <strong className="text-[#111827]">Office Cabin:</strong> {selectedFaculty.cabin}
                      </div>
                    </div>
                  </div>

                  <div className="p-4 bg-[#F8F9FA] border-t border-stone-200 flex justify-end">
                    <button
                      onClick={() => setSelectedFaculty(null)}
                      className="px-5 py-2 rounded-xl bg-stone-800 text-white text-xs font-semibold hover:bg-stone-900 transition-colors"
                    >
                      Close Profile
                    </button>
                  </div>
                </motion.div>
              </div>
            )}
          </AnimatePresence>
        </motion.div>
      )}

      {/* ============================================================ */}
      {/* 5. SYLLABUS & TIMETABLE SECTION */}
      {/* ============================================================ */}
      {activeTab === 'syllabus' && (
        <motion.div 
          initial={{ opacity: 0, y: 16 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.45 }}
          className="space-y-8"
        >
          <div className="border-b border-stone-200 pb-4">
            <h2 className="text-2xl sm:text-3xl font-extrabold text-[#111827] tracking-tight">Curriculum, Syllabus & Timetables</h2>
            <p className="text-xs sm:text-sm text-[#4B5563] mt-1">
              Autonomous Credit Framework under VTU Belagavi for B.E. Information Science & Engineering (2026-27 Scheme)
            </p>
          </div>

          {/* Timetables Download Strip */}
          <div className="relative overflow-hidden bg-[#111827] rounded-3xl p-6 sm:p-8 text-white shadow-xl flex flex-col md:flex-row items-center justify-between gap-5 border border-stone-800">
            <div>
              <span className="text-[11px] font-bold text-[#D95D39] uppercase tracking-wider">Academic Year 2026-27</span>
              <h3 className="text-lg sm:text-xl font-bold text-white mt-0.5">Semester Class Timetables & Schedules</h3>
              <p className="text-xs text-stone-300">Download official semester time tables approved by Dean Academics & HOD.</p>
            </div>
            <div className="flex flex-wrap gap-2">
              {TIMETABLES.map((tt) => (
                <motion.a
                  key={tt.sem}
                  href={tt.pdfLink}
                  target="_blank"
                  rel="noreferrer"
                  whileHover={{ scale: 1.03 }}
                  whileTap={{ scale: 0.97 }}
                  className="bg-white/10 hover:bg-white/20 text-white text-xs font-semibold px-3 py-1.5 rounded-xl border border-white/20 flex items-center space-x-1.5 transition-all shadow-2xs"
                >
                  <Download className="w-3.5 h-3.5 text-[#D95D39]" />
                  <span>{tt.sem}</span>
                </motion.a>
              ))}
            </div>
          </div>

          {/* Year Switcher (Framer Motion Pill) */}
          <div className="flex space-x-2 border-b border-stone-200 pb-2 overflow-x-auto">
            {SYLLABUS_DATA.years.map((y) => {
              const isActive = syllabusYear === y.year;
              return (
                <button
                  key={y.year}
                  onClick={() => setSyllabusYear(y.year)}
                  className={`relative px-4 py-2.5 rounded-xl text-xs font-semibold whitespace-nowrap transition-colors ${
                    isActive ? 'text-white' : 'text-[#4B5563] hover:text-[#111827] hover:bg-[#F4EFEA]'
                  }`}
                >
                  {isActive && (
                    <motion.div
                      layoutId="activeSyllabusYearPill"
                      className="absolute inset-0 bg-[#D95D39] rounded-xl shadow-xs"
                      transition={{ type: "spring", stiffness: 380, damping: 30 }}
                    />
                  )}
                  <span className="relative z-10">{y.year}</span>
                </button>
              );
            })}
          </div>

          {/* Selected Year Syllabus Content */}
          {(() => {
            const currentYear = SYLLABUS_DATA.years.find(y => y.year === syllabusYear) || SYLLABUS_DATA.years[2];
            return (
              <div className="space-y-6">
                <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 bg-white p-4 sm:p-5 rounded-2xl border border-stone-200 card-elevation">
                  <div>
                    <span className="text-xs font-bold text-[#111827] uppercase tracking-wider">{currentYear.year} Autonomous Scheme</span>
                    <p className="text-[11px] text-[#4B5563] mt-0.5">Browse & view official 2024-25, 2025-26, and 2026-27 syllabus PDFs across all 4 years</p>
                  </div>
                  <motion.button
                    type="button"
                    onClick={() => openSyllabusModal(currentYear.year)}
                    whileHover={{ scale: 1.02 }}
                    whileTap={{ scale: 0.98 }}
                    className="cursor-pointer bg-[#D95D39] hover:bg-[#C84B28] text-white text-xs font-semibold px-4 py-2.5 rounded-xl flex items-center justify-center space-x-2 shadow-xs transition-colors self-start sm:self-auto"
                  >
                    <BookOpen className="w-3.5 h-3.5 text-white" />
                    <span>View Syllabus PDFs (2024–26)</span>
                  </motion.button>
                </div>

                <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                  {currentYear.semesters.map((sem) => (
                    <div key={sem.sem} className="bg-white rounded-2xl border border-stone-200 overflow-hidden card-elevation">
                      <div className="bg-[#111827] text-white px-5 py-3 font-bold text-xs uppercase tracking-wider flex items-center justify-between border-b border-stone-800">
                        <span>{sem.sem}</span>
                        <span className="text-[11px] text-stone-300 font-mono font-bold">SDMCET B.E. ISE</span>
                      </div>
                      <div className="divide-y divide-stone-100">
                        {sem.courses.map((c) => (
                          <div key={c.code} className="p-4 hover:bg-[#F8F9FA] transition-colors flex items-center justify-between text-xs">
                            <div className="space-y-1">
                              <span className="font-mono font-bold text-[#111827] text-[11px] bg-[#F4EFEA] px-2 py-0.5 rounded border border-stone-200">
                                {c.code}
                              </span>
                              <h4 className="font-semibold text-[#111827] text-xs mt-1">{c.title}</h4>
                              {c.faculty && (
                                <p className="text-[11px] text-[#4B5563] flex items-center space-x-1">
                                  <span>Instructor:</span>
                                  <strong className="text-[#111827] font-medium">{c.faculty}</strong>
                                </p>
                              )}
                            </div>
                            <div className="text-right shrink-0">
                              <span className="bg-[#F4EFEA] text-[#111827] px-2 py-0.5 rounded font-mono font-bold text-[11px] border border-stone-200">
                                {c.credits} Credits
                              </span>
                              <div className="text-[10px] text-stone-400 mt-1">{c.type}</div>
                            </div>
                          </div>
                        ))}
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            );
          })()}
        </motion.div>
      )}

      {/* ============================================================ */}
      {/* 6. PLACEMENTS & CAREER RECORDS SECTION */}
      {/* ============================================================ */}
      {activeTab === 'placements' && (() => {
        const matchesYearFilter = (itemYear) => {
          if (placementYearFilter === 'all') return true;
          const startYear = placementYearFilter.split('-')[0];
          return String(itemYear || '').startsWith(startYear);
        };

        const filteredIseOffers = ISE_PLACEMENT_OFFERS.filter(item => {
          const matchesYear = matchesYearFilter(item.year);
          const matchesSearch = !placementSearch.trim() || 
            item.year.toLowerCase().includes(placementSearch.toLowerCase().trim()) ||
            item.highlight.toLowerCase().includes(placementSearch.toLowerCase().trim());
          return matchesYear && matchesSearch;
        });

        const filteredIsePlaced = ISE_PLACED_STUDENTS.filter(item => {
          const matchesYear = matchesYearFilter(item.year);
          const matchesSearch = !placementSearch.trim() || 
            item.year.toLowerCase().includes(placementSearch.toLowerCase().trim()) ||
            item.notes.toLowerCase().includes(placementSearch.toLowerCase().trim()) ||
            item.status.toLowerCase().includes(placementSearch.toLowerCase().trim());
          return matchesYear && matchesSearch;
        });

        return (
          <motion.div 
            initial={{ opacity: 0, y: 16 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.45 }}
            className="space-y-8"
          >
            {/* Header & Context */}
            <div className="border-b border-stone-200 pb-5">
              <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
                <div>
                  <div className="flex items-center space-x-2">
                    <span className="text-[10px] font-bold tracking-widest text-[#C84B28] uppercase bg-[#F4EFEA] px-2.5 py-0.5 rounded-full border border-[#EADBCE]">
                      Training & Placement Cell
                    </span>
                    <span className="text-[10px] font-semibold text-[#4B5563] bg-white border border-stone-200 px-2 py-0.5 rounded-full">
                      Official Training & Placement Records
                    </span>
                  </div>
                  <h2 className="text-2xl sm:text-3xl font-extrabold text-[#111827] tracking-tight mt-1.5 font-['Plus_Jakarta_Sans']">
                    Campus Placements & Industry Recruitments
                  </h2>
                  <p className="text-xs sm:text-sm text-[#4B5563] mt-1 max-w-2xl">
                    Verified recruitment statistics, annual compensation benchmarks, and department-wise recruitment distribution for SDMCET Dharwad and Department of Information Science & Engineering.
                  </p>
                </div>
              </div>
            </div>

            {/* ======================================================== */}
            {/* 1. OVERALL COLLEGE PLACEMENT STATISTICS (DISPLAYED FIRST) */}
            {/* ======================================================== */}
            <div className="space-y-4">
              <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
                <div className="flex items-center space-x-2">
                  <span className="w-2.5 h-2.5 rounded-full bg-[#111827]" />
                  <h3 className="text-sm sm:text-base font-bold text-[#111827] uppercase tracking-wider">
                    1. College-Wide Placement Statistics (Overall Institution)
                  </h3>
                </div>
                <span className="text-[11px] font-semibold px-2.5 py-0.5 rounded-lg bg-[#F4EFEA] text-[#111827] border border-stone-200 self-start sm:self-auto">
                  6 Academic Cycles (2020 – 2026*)
                </span>
              </div>

              {/* Overall College Summary KPI Cards */}
              <div className="grid grid-cols-2 lg:grid-cols-5 gap-3.5">
                <div className="p-4 rounded-2xl bg-white border border-stone-200 card-elevation">
                  <span className="text-[11px] font-semibold text-[#4B5563] block">Total Offers</span>
                  <span className="text-2xl font-extrabold text-[#111827] mt-1 block">4,023</span>
                  <span className="text-[10px] text-stone-500">Across 6 Placement Cycles</span>
                </div>

                <div className="p-4 rounded-2xl bg-white border border-stone-200 card-elevation">
                  <span className="text-[11px] font-semibold text-[#4B5563] block">Students Placed</span>
                  <span className="text-2xl font-extrabold text-[#111827] mt-1 block">2,563</span>
                  <span className="text-[10px] text-stone-500">Unique Engineers Recruited</span>
                </div>

                <div className="p-4 rounded-2xl bg-[#F4EFEA] border border-[#EADBCE] card-elevation">
                  <span className="text-[11px] font-semibold text-[#C84B28] block">Highest Package</span>
                  <span className="text-2xl font-extrabold text-[#D95D39] mt-1 block">
                    ₹43.94 <span className="text-sm font-bold">LPA</span>
                  </span>
                  <span className="text-[10px] text-[#4B5563]">Peak Tech Compensation</span>
                </div>

                <div className="p-4 rounded-2xl bg-white border border-stone-200 card-elevation">
                  <span className="text-[11px] font-semibold text-[#4B5563] block">Average Package</span>
                  <span className="text-2xl font-extrabold text-[#111827] mt-1 block">
                    ₹4.87 <span className="text-sm font-bold">LPA</span>
                  </span>
                  <span className="text-[10px] text-stone-500">Median Benchmark</span>
                </div>

                <div className="col-span-2 lg:col-span-1 p-4 rounded-2xl bg-white border border-stone-200 card-elevation">
                  <span className="text-[11px] font-semibold text-[#4B5563] block">Companies Visited</span>
                  <span className="text-2xl font-extrabold text-[#111827] mt-1 block">
                    131+ <span className="text-sm font-normal text-stone-400">/ yr</span>
                  </span>
                  <span className="text-[10px] text-stone-500">640 Cumulative Visits</span>
                </div>
              </div>

              {/* Overall College Statistics Table */}
              <div className="border border-stone-200 rounded-2xl overflow-hidden bg-white card-elevation">
                <div className="bg-[#F8F9FA] px-5 py-3 border-b border-stone-200 flex flex-col sm:flex-row sm:items-center justify-between gap-2">
                  <div>
                    <h4 className="text-xs font-bold text-[#111827]">Annual College-Wide Placement Records Table</h4>
                    <p className="text-[11px] text-[#4B5563]">Official placement metrics recorded by SDMCET Central Training & Placement Cell</p>
                  </div>
                  <span className="text-[10px] font-mono font-semibold text-stone-500">Source: datas/ISE PLACEMENTS RECORDS.docx</span>
                </div>

                <div className="overflow-x-auto">
                  <table className="w-full text-xs text-left">
                    <thead className="bg-[#F8F9FA] text-[#4B5563] border-b border-stone-200 text-[11px] font-bold">
                      <tr>
                        <th className="px-5 py-3">Placement Year</th>
                        <th className="px-4 py-3 text-center">Companies Visited</th>
                        <th className="px-4 py-3 text-center">Number of Offers</th>
                        <th className="px-4 py-3 text-center">Avg. Package (₹ LPA)</th>
                        <th className="px-4 py-3 text-center">Highest Package (₹ LPA)</th>
                        <th className="px-4 py-3 text-center">Students Placed</th>
                        <th className="px-5 py-3 text-right">Status</th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-stone-100">
                      {COLLEGE_PLACEMENT_STATS.map((row) => (
                        <tr key={row.year} className="hover:bg-[#F8F9FA] transition-colors">
                          <td className="px-5 py-3 font-mono font-bold text-[#111827]">
                            {row.year}
                          </td>
                          <td className="px-4 py-3 text-center font-mono font-semibold text-[#111827]">
                            {row.companiesVisited}
                          </td>
                          <td className="px-4 py-3 text-center font-mono font-bold text-[#D95D39]">
                            {row.offersCount}
                          </td>
                          <td className="px-4 py-3 text-center font-mono font-semibold text-[#111827]">
                            ₹{Number(row.avgPackageLpa).toFixed(2)}
                          </td>
                          <td className="px-4 py-3 text-center font-mono font-extrabold text-[#111827] bg-[#F4EFEA]/60">
                            ₹{Number(row.highestPackageLpa).toFixed(2)}
                          </td>
                          <td className="px-4 py-3 text-center font-mono font-bold text-[#111827]">
                            {row.studentsPlaced}
                          </td>
                          <td className="px-5 py-3 text-right">
                            <span className={`px-2.5 py-0.5 rounded-full text-[10px] font-bold ${
                              row.isOngoing 
                                ? 'bg-[#F4EFEA] text-[#C84B28] border border-[#EADBCE]' 
                                : 'bg-stone-100 text-[#4B5563] border border-stone-200'
                            }`}>
                              {row.isOngoing ? 'Ongoing Drive *' : 'Completed'}
                            </span>
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </div>
            </div>

            {/* ============================================================ */}
            {/* 2. STRICTLY ISE DEPARTMENT PLACEMENT RECORDS (TABLES A & B)  */}
            {/* ============================================================ */}
            <div className="space-y-6 pt-2">
              <div className="bg-white rounded-3xl p-6 sm:p-8 border border-stone-200 card-elevation space-y-6">
                
                {/* ISE Section Header */}
                <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-stone-100 pb-5">
                  <div>
                    <div className="flex items-center space-x-2">
                      <span className="w-2.5 h-2.5 rounded-full bg-[#D95D39]" />
                      <h3 className="text-base sm:text-lg font-bold text-[#111827] tracking-tight">
                        2. Information Science & Engineering (ISE) Department Placements
                      </h3>
                    </div>
                    <p className="text-xs text-[#4B5563] mt-1">
                      Filtered strictly for the Information Science & Engineering cohort from the college-wide branch tables.
                    </p>
                  </div>

                  {/* Summary badges */}
                  <div className="flex items-center flex-wrap gap-2">
                    <span className="px-3 py-1 rounded-xl bg-[#F4EFEA] border border-[#EADBCE] text-[#C84B28] text-xs font-bold font-mono">
                      488 Cumulative ISE Offers
                    </span>
                    <span className="px-3 py-1 rounded-xl bg-[#F8F9FA] border border-stone-200 text-[#111827] text-xs font-bold font-mono">
                      298 ISE Students Placed
                    </span>
                    <span className="px-3 py-1 rounded-xl bg-white border border-stone-200 text-[#4B5563] text-xs font-semibold">
                      ~1.64 Offers / Student
                    </span>
                  </div>
                </div>

                {/* Search & Filter Controls */}
                <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
                  <div className="relative w-full sm:w-72">
                    <Search className="w-3.5 h-3.5 text-stone-400 absolute left-3 top-1/2 -translate-y-1/2" />
                    <input
                      type="text"
                      value={placementSearch}
                      onChange={(e) => setPlacementSearch(e.target.value)}
                      placeholder="Search year or highlight..."
                      className="w-full pl-9 pr-8 py-2 rounded-xl border border-stone-200 text-xs text-[#111827] focus:outline-none focus:ring-2 focus:ring-[#D95D39]/20 focus:border-[#D95D39] bg-white shadow-2xs"
                    />
                    {placementSearch && (
                      <button
                        type="button"
                        onClick={() => setPlacementSearch('')}
                        className="absolute right-2.5 top-1/2 -translate-y-1/2 text-stone-400 hover:text-[#111827]"
                      >
                        <X className="w-3 h-3" />
                      </button>
                    )}
                  </div>

                  <div className="flex items-center flex-wrap gap-1.5">
                    <span className="text-[11px] font-bold text-[#4B5563] mr-1">Year Filter:</span>
                    {['all', '2025-26*', '2024-25', '2023-24', '2022-23', '2021-22', '2020-21'].map(yr => (
                      <button
                        key={yr}
                        type="button"
                        onClick={() => setPlacementYearFilter(yr)}
                        className={`px-2.5 py-1 rounded-lg text-xs font-semibold transition-all ${
                          placementYearFilter === yr
                            ? 'bg-[#D95D39] text-white shadow-2xs'
                            : 'bg-[#F8F9FA] text-[#4B5563] hover:text-[#111827] border border-stone-200'
                        }`}
                      >
                        {yr === 'all' ? 'All Years' : yr}
                      </button>
                    ))}
                  </div>
                </div>

                {/* The Two Dedicated ISE Tables */}
                <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                  
                  {/* Table 1: ISE Department-Wise Offers */}
                  <div className="border border-stone-200 rounded-2xl overflow-hidden bg-white shadow-2xs flex flex-col justify-between">
                    <div>
                      <div className="bg-[#F8F9FA] px-5 py-3 border-b border-stone-200 flex items-center justify-between">
                        <div className="flex items-center space-x-2">
                          <span className="w-2 h-2 rounded-full bg-[#D95D39]" />
                          <h4 className="text-xs font-bold text-[#111827]">Table A: ISE Department Offers Record</h4>
                        </div>
                        <span className="text-[10px] font-mono text-[#C84B28] bg-[#F4EFEA] border border-[#EADBCE] px-2 py-0.5 rounded-md font-bold">
                          Total: 488 Offers
                        </span>
                      </div>

                      {filteredIseOffers.length > 0 ? (
                        <div className="overflow-x-auto">
                          <table className="w-full text-xs text-left">
                            <thead className="bg-[#F8F9FA] text-[#4B5563] border-b border-stone-200 text-[11px] font-bold">
                              <tr>
                                <th className="px-4 py-2.5">Placement Year</th>
                                <th className="px-4 py-2.5 text-center">ISE Offers</th>
                                <th className="px-4 py-2.5 text-center">College Total</th>
                                <th className="px-4 py-2.5 text-center">ISE Share</th>
                                <th className="px-4 py-2.5 text-right">Remarks</th>
                              </tr>
                            </thead>
                            <tbody className="divide-y divide-stone-100">
                              {filteredIseOffers.map(row => (
                                <tr key={row.year} className="hover:bg-[#F8F9FA] transition-colors">
                                  <td className="px-4 py-3 font-mono font-bold text-[#111827]">
                                    {row.year}
                                  </td>
                                  <td className="px-4 py-3 text-center">
                                    <span className="font-mono font-extrabold text-sm text-[#D95D39] bg-[#F4EFEA] border border-[#EADBCE] px-2 py-0.5 rounded-md">
                                      {row.iseOffers}
                                    </span>
                                  </td>
                                  <td className="px-4 py-3 text-center font-mono font-semibold text-stone-500">
                                    {row.collegeTotalOffers}
                                  </td>
                                  <td className="px-4 py-3 text-center font-mono font-bold text-[#111827]">
                                    {row.iseSharePct}%
                                  </td>
                                  <td className="px-4 py-3 text-right">
                                    <span className={`text-[10px] font-semibold px-2 py-0.5 rounded-md ${
                                      row.isOngoing ? 'bg-[#F4EFEA] text-[#C84B28] border border-[#EADBCE]' : 'text-[#4B5563]'
                                    }`}>
                                      {row.isOngoing ? 'Ongoing *' : 'Confirmed'}
                                    </span>
                                  </td>
                                </tr>
                              ))}
                            </tbody>
                          </table>
                        </div>
                      ) : (
                        <div className="py-8 text-center text-xs text-[#4B5563] space-y-1">
                          <p className="font-semibold text-[#111827]">No offer records found matching your filter</p>
                          <p className="text-[11px] text-stone-400">Try resetting the year filter or search box above.</p>
                        </div>
                      )}
                    </div>

                    <div className="bg-[#F8F9FA] px-4 py-2.5 border-t border-stone-200 text-[11px] text-[#4B5563] flex items-center justify-between">
                      <span>Cumulative ISE Department Offers:</span>
                      <span className="font-mono font-bold text-[#111827]">488 Offers</span>
                    </div>
                  </div>

                  {/* Table 2: ISE Department-Wise Placed Students */}
                  <div className="border border-stone-200 rounded-2xl overflow-hidden bg-white shadow-2xs flex flex-col justify-between">
                    <div>
                      <div className="bg-[#F8F9FA] px-5 py-3 border-b border-stone-200 flex items-center justify-between">
                        <div className="flex items-center space-x-2">
                          <span className="w-2 h-2 rounded-full bg-[#111827]" />
                          <h4 className="text-xs font-bold text-[#111827]">Table B: ISE Students Placed Record</h4>
                        </div>
                        <span className="text-[10px] font-mono text-[#111827] bg-stone-100 border border-stone-200 px-2 py-0.5 rounded-md font-bold">
                          Total: 298 Placed
                        </span>
                      </div>

                      {filteredIsePlaced.length > 0 ? (
                        <div className="overflow-x-auto">
                          <table className="w-full text-xs text-left">
                            <thead className="bg-[#F8F9FA] text-[#4B5563] border-b border-stone-200 text-[11px] font-bold">
                              <tr>
                                <th className="px-4 py-2.5">Placement Year</th>
                                <th className="px-4 py-2.5 text-center">ISE Placed</th>
                                <th className="px-4 py-2.5 text-center">College Total</th>
                                <th className="px-4 py-2.5 text-center">Placement Share</th>
                                <th className="px-4 py-2.5 text-right">Status</th>
                              </tr>
                            </thead>
                            <tbody className="divide-y divide-stone-100">
                              {filteredIsePlaced.map(row => (
                                <tr key={row.year} className="hover:bg-[#F8F9FA] transition-colors">
                                  <td className="px-4 py-3 font-mono font-bold text-[#111827]">
                                    {row.year}
                                  </td>
                                  <td className="px-4 py-3 text-center">
                                    <span className="font-mono font-extrabold text-sm text-[#111827] bg-[#F8F9FA] border border-stone-200 px-2 py-0.5 rounded-md">
                                      {row.isePlaced}
                                    </span>
                                  </td>
                                  <td className="px-4 py-3 text-center font-mono font-semibold text-stone-500">
                                    {row.collegeTotalPlaced}
                                  </td>
                                  <td className="px-4 py-3 text-center font-mono font-bold text-[#111827]">
                                    {row.iseSharePct}%
                                  </td>
                                  <td className="px-4 py-3 text-right">
                                    <span className={`px-2.5 py-0.5 rounded-full text-[10px] font-bold ${
                                      row.isOngoing 
                                        ? 'bg-[#F4EFEA] text-[#C84B28] border border-[#EADBCE]' 
                                        : 'bg-stone-100 text-[#4B5563] border border-stone-200'
                                    }`}>
                                      {row.status}
                                    </span>
                                  </td>
                                </tr>
                              ))}
                            </tbody>
                          </table>
                        </div>
                      ) : (
                        <div className="py-8 text-center text-xs text-[#4B5563] space-y-1">
                          <p className="font-semibold text-[#111827]">No student placement records found matching your filter</p>
                          <p className="text-[11px] text-stone-400">Try resetting the year filter or search box above.</p>
                        </div>
                      )}
                    </div>

                    <div className="bg-[#F8F9FA] px-4 py-2.5 border-t border-stone-200 text-[11px] text-[#4B5563] flex items-center justify-between">
                      <span>Cumulative ISE Placed Graduates:</span>
                      <span className="font-mono font-bold text-[#111827]">298 Students</span>
                    </div>
                  </div>
                </div>

                {/* Recruiters Showcase */}
                <div className="pt-6 border-t border-stone-100 space-y-4">
                  <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
                    <div>
                      <h4 className="text-sm font-bold text-[#111827]">Prominent Employers & Tech Recruiters for ISE</h4>
                      <p className="text-xs text-[#4B5563]">Leading multinational corporations and technology innovators hiring from SDMCET ISE</p>
                    </div>
                    <span className="text-[11px] font-semibold text-[#C84B28] bg-[#F4EFEA] border border-[#EADBCE] px-2.5 py-0.5 rounded-lg">
                      Tier-1 Campus Recruiters
                    </span>
                  </div>

                  <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-4 gap-3">
                    {PROMINENT_RECRUITERS.map((comp) => (
                      <div 
                        key={comp.name} 
                        className="p-3.5 rounded-xl bg-[#F8F9FA] border border-stone-200 hover:border-[#D95D39]/30 transition-all flex flex-col justify-between space-y-2"
                      >
                        <div className="space-y-1">
                          <span className={`text-[10px] font-bold px-2 py-0.5 rounded-md inline-block ${
                            comp.tier.includes('Super') 
                              ? 'bg-[#111827] text-white' 
                              : comp.tier.includes('Dream') 
                                ? 'bg-[#F4EFEA] text-[#C84B28] border border-[#EADBCE]' 
                                : 'bg-white text-[#4B5563] border border-stone-200'
                          }`}>
                            {comp.tier}
                          </span>
                          <h5 className="font-bold text-xs text-[#111827] leading-tight">{comp.name}</h5>
                        </div>
                        <span className="text-[10px] text-[#4B5563] border-t border-stone-200/60 pt-1.5 block">
                          {comp.domain}
                        </span>
                      </div>
                    ))}
                  </div>
                </div>

              </div>
            </div>

          </motion.div>
        );
      })()}

      {/* Syllabus Multi-Year PDF Popup Window (2024-25, 2025-26, 2026-27) */}
      <AnimatePresence>
        {showSyllabusModal && (() => {
          const activeBatch = SYLLABUS_PDF_ARCHIVE.find(b => b.academicYear === modalAcademicYear) || SYLLABUS_PDF_ARCHIVE[2];
          const activeDoc = activeBatch.years.find(y => y.year === modalStudyYear) || activeBatch.years[0];
          return (
            <div
              onClick={() => setShowSyllabusModal(false)}
              className="fixed inset-0 z-[100] flex items-center justify-center p-3 sm:p-6 bg-black/75 backdrop-blur-xs"
            >
              <motion.div
                initial={{ opacity: 0, scale: 0.95, y: 12 }}
                animate={{ opacity: 1, scale: 1, y: 0 }}
                exit={{ opacity: 0, scale: 0.95, y: 12 }}
                onClick={(e) => e.stopPropagation()}
                role="dialog"
                aria-modal="true"
                aria-label="ISE Department Syllabus Archive"
                className="bg-white rounded-3xl max-w-5xl w-full max-h-[92vh] overflow-hidden shadow-2xl border border-stone-200 flex flex-col"
              >
                {/* Header */}
                <div className="bg-[#111827] text-white px-5 sm:px-6 py-4 flex items-center justify-between gap-4 border-b border-stone-800 shrink-0">
                  <div className="flex items-center space-x-3">
                    <div className="w-10 h-10 rounded-xl bg-white/10 border border-white/15 flex items-center justify-center shrink-0">
                      <BookOpen className="w-5 h-5 text-[#D95D39]" />
                    </div>
                    <div>
                      <span className="text-[10px] font-bold text-[#D95D39] uppercase tracking-wider block">
                        SDMCET ISE Official Curriculum Archive
                      </span>
                      <h3 className="text-base sm:text-lg font-bold text-white leading-tight">
                        Syllabus Books (2024–25, 2025–26 & 2026–27)
                      </h3>
                    </div>
                  </div>
                  <button
                    type="button"
                    aria-label="Close syllabus popup"
                    onClick={() => setShowSyllabusModal(false)}
                    className="cursor-pointer text-stone-300 hover:text-white p-2 rounded-xl hover:bg-white/10 transition-colors shrink-0"
                  >
                    <X className="w-5 h-5 pointer-events-none" />
                  </button>
                </div>

                {/* Body */}
                <div className="p-4 sm:p-6 overflow-y-auto space-y-4 flex-1">
                  {/* Academic Year Buttons (2024-25, 2025-26, 2026-27) */}
                  <div className="space-y-2">
                    <div className="flex items-center space-x-1.5 text-[11px] font-bold uppercase tracking-wider text-[#4B5563]">
                      <Calendar className="w-3.5 h-3.5 text-[#D95D39]" />
                      <span>1. Select Academic Year</span>
                    </div>
                    <div className="grid grid-cols-3 gap-2.5">
                      {SYLLABUS_PDF_ARCHIVE.map((batch) => {
                        const selected = modalAcademicYear === batch.academicYear;
                        return (
                          <button
                            key={batch.academicYear}
                            type="button"
                            onClick={() => setModalAcademicYear(batch.academicYear)}
                            className={`cursor-pointer px-3 py-2.5 rounded-xl border text-left transition-all ${
                              selected
                                ? 'bg-[#D95D39] border-[#D95D39] text-white shadow-sm'
                                : 'bg-[#F8F9FA] border-stone-200 text-[#111827] hover:border-[#D95D39]/50 hover:bg-[#F4EFEA]'
                            }`}
                          >
                            <div className="text-xs sm:text-sm font-extrabold">{batch.academicYear}</div>
                            <div className={`text-[10px] sm:text-[11px] font-medium ${selected ? 'text-white/90' : 'text-[#4B5563]'}`}>
                              I – IV Year PDFs
                            </div>
                          </button>
                        );
                      })}
                    </div>
                  </div>

                  {/* Study Year Selector (I, II, III, IV Year) */}
                  <div className="space-y-2">
                    <div className="flex items-center space-x-1.5 text-[11px] font-bold uppercase tracking-wider text-[#4B5563]">
                      <FileText className="w-3.5 h-3.5 text-[#D95D39]" />
                      <span>2. Select B.E. Study Year ({activeBatch.academicYear})</span>
                    </div>
                    <div className="grid grid-cols-2 sm:grid-cols-4 gap-2">
                      {activeBatch.years.map((item) => {
                        const selected = activeDoc.year === item.year;
                        return (
                          <button
                            key={item.pdfUrl}
                            type="button"
                            onClick={() => setModalStudyYear(item.year)}
                            className={`cursor-pointer px-3 py-2 rounded-xl border text-xs font-semibold transition-all text-center ${
                              selected
                                ? 'bg-[#111827] border-[#111827] text-white shadow-xs'
                                : 'bg-white border-stone-200 text-[#4B5563] hover:text-[#111827] hover:bg-[#F8F9FA]'
                            }`}
                          >
                            {item.shortYear}
                          </button>
                        );
                      })}
                    </div>
                  </div>

                  {/* Selected PDF Action Strip & Live Embedded Viewer */}
                  <div className="rounded-2xl border border-stone-200 overflow-hidden bg-[#F8F9FA]">
                    <div className="px-4 py-3 bg-white border-b border-stone-200 flex flex-col sm:flex-row sm:items-center justify-between gap-2.5">
                      <div>
                        <span className="text-[10px] font-mono uppercase tracking-wider text-[#D95D39] font-bold">
                          {activeBatch.tag} • {activeDoc.shortYear}
                        </span>
                        <h4 className="text-xs sm:text-sm font-bold text-[#111827]">{activeDoc.title}</h4>
                      </div>
                      <div className="flex items-center flex-wrap gap-2">
                        <a
                          href={activeDoc.pdfUrl}
                          target="_blank"
                          rel="noreferrer"
                          className="px-3 py-1.5 rounded-lg border border-stone-200 bg-[#F8F9FA] hover:bg-[#F4EFEA] text-[#111827] text-xs font-semibold flex items-center space-x-1.5 transition-colors"
                        >
                          <ExternalLink className="w-3.5 h-3.5 text-[#D95D39]" />
                          <span>Open New Tab</span>
                        </a>
                        <a
                          href={activeDoc.pdfUrl}
                          download={activeDoc.fileName}
                          className="px-3.5 py-1.5 rounded-lg bg-[#D95D39] hover:bg-[#C84B28] text-white text-xs font-semibold flex items-center space-x-1.5 transition-colors shadow-2xs"
                        >
                          <Download className="w-3.5 h-3.5 text-white" />
                          <span>Download PDF</span>
                        </a>
                      </div>
                    </div>

                    <iframe
                      key={activeDoc.pdfUrl}
                      title={activeDoc.title}
                      src={activeDoc.pdfUrl}
                      className="w-full h-[46vh] min-h-[320px] bg-white"
                    />
                  </div>
                </div>
              </motion.div>
            </div>
          );
        })()}
      </AnimatePresence>

    </div>
  );
}
