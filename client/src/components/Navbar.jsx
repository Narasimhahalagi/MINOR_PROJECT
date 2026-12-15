import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { 
  GraduationCap, 
  Building2, 
  LogIn, 
  BookOpen, 
  Users, 
  Target, 
  Award,
  LayoutDashboard,
  Briefcase,
  ChevronDown,
  Calendar,
  Check,
  ShieldCheck,
  Camera
} from 'lucide-react';
import { DEPARTMENT_INFO, SYLLABUS_PDF_ARCHIVE } from '../data/sdmcetData';

export default function Navbar({
  activeTab,
  setActiveTab,
  currentUser,
  onOpenLogin,
  syllabusAcademicYear = '2026-27',
  onSelectSyllabusYear
}) {
  const isOverview = activeTab === 'overview';
  const [hoveredTab, setHoveredTab] = useState(null);
  const [syllabusMenuOpen, setSyllabusMenuOpen] = useState(false);

  const navItems = [
    { id: 'overview', label: 'Overview', icon: Building2 },
    { id: 'vision-mission', label: 'Vision & Mission', icon: Target },
    { id: 'peos-pos', label: 'PEOs & POs', icon: Award },
    { id: 'faculty', label: 'Faculty Directory', icon: Users },
    { id: 'syllabus', label: 'Syllabus & Timetable', icon: BookOpen },
    { id: 'placements', label: 'Placements', icon: Briefcase },
    { id: 'communities', label: 'Communities', icon: ShieldCheck },
    { id: 'gallery', label: 'Activities & Gallery', icon: Camera }
  ];

  const handleSelect = (id) => {
    setHoveredTab(null);
    setActiveTab(id);
  };

  return (
    <header className="sticky top-0 z-50 w-full transition-all duration-300">
      {/* Main Navigation Bar - Spacious, Taller & Airy */}
      <div className="glass-panel border-b border-stone-200 shadow-2xs">
        <div className={`max-w-7xl mx-auto px-4 sm:px-8 transition-all duration-300 ${isOverview ? 'py-5 sm:py-6' : 'py-4'}`}>
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
            
            {/* Brand Area */}
            <motion.div 
              whileHover={{ scale: 1.01 }}
              whileTap={{ scale: 0.99 }}
              className="flex items-center space-x-3.5 cursor-pointer select-none group"
              onClick={() => handleSelect('overview')}
            >
              {/* Emblem Badge with Terracotta Accent */}
              <div className="w-11 h-11 rounded-xl bg-[#111827] flex items-center justify-center text-[#D95D39] font-extrabold shadow-sm border border-stone-800 shrink-0 group-hover:border-[#D95D39]/60 transition-colors">
                <GraduationCap className="w-6 h-6 text-[#D95D39] group-hover:scale-110 transition-transform" />
              </div>

              {/* Department Header Branding:
                  HOME/OVERVIEW ONLY RULE:
                  Full Department Title and Program Subtitle ONLY show on Overview / Homepage!
                  On all other internal public pages, they are hidden to eliminate clutter. */}
              {isOverview ? (
                <div>
                  <div className="flex items-center space-x-2">
                    <span className="text-[11px] font-bold tracking-widest text-[#C84B28] uppercase bg-[#F4EFEA] px-2.5 py-0.5 rounded-full border border-[#EADBCE]">
                      {DEPARTMENT_INFO.institution}
                    </span>
                  </div>
                  <h1 className="text-lg sm:text-xl font-extrabold text-[#111827] tracking-tight leading-tight mt-1 font-['Plus_Jakarta_Sans']">
                    Department of Information Science & Engineering
                  </h1>
                  <p className="text-xs sm:text-[13px] text-[#4B5563] hidden sm:block tracking-normal mt-0.5">
                    Autonomous B.E. Program in Contemporary Computing, AI & Cybersecurity
                  </p>
                </div>
              ) : (
                <div className="flex items-center space-x-2.5">
                  <div>
                    <span className="text-sm sm:text-base font-extrabold text-[#111827] tracking-tight font-['Plus_Jakarta_Sans'] block">
                      SDMCET <span className="text-[#D95D39]">ISE</span>
                    </span>
                    <span className="text-[11px] text-[#4B5563] font-medium block">
                      Autonomous VTU Belagavi
                    </span>
                  </div>
                  <span className="text-stone-300 font-light">/</span>
                  <span className="text-xs sm:text-sm font-semibold text-[#111827] bg-[#F4EFEA] px-3 py-1 rounded-lg border border-[#EADBCE]">
                    {navItems.find(n => n.id === activeTab)?.label || 'Department Portal'}
                  </span>
                </div>
              )}
            </motion.div>

            {/* Right Side: Sign In / Session Access */}
            <div className="flex items-center space-x-2.5 self-end md:self-center">
              {currentUser ? (
                <motion.button
                  type="button"
                  whileHover={{ scale: 1.03, y: -1 }}
                  whileTap={{ scale: 0.97 }}
                  onClick={() => handleSelect('dashboard')}
                  className="cursor-pointer bg-[#D95D39] hover:bg-[#C84B28] text-white text-sm font-semibold px-4 sm:px-5 py-2.5 rounded-xl shadow-sm hover:shadow-md transition-all flex items-center space-x-2"
                >
                  <LayoutDashboard className="w-4 h-4 text-white" />
                  <span>Return to My Dashboard</span>
                  <span className="bg-black/20 text-white text-xs font-mono px-2 py-0.5 rounded ml-1">
                    {currentUser.username}
                  </span>
                </motion.button>
              ) : (
                <motion.button
                  type="button"
                  whileHover={{ scale: 1.03, y: -1 }}
                  whileTap={{ scale: 0.97 }}
                  onClick={onOpenLogin}
                  className="cursor-pointer bg-[#D95D39] hover:bg-[#C84B28] text-white text-sm font-semibold px-4 sm:px-5 py-2.5 rounded-xl transition-all shadow-sm hover:shadow-md flex items-center space-x-2"
                >
                  <LogIn className="w-4 h-4 text-white" />
                  <span>Portal Sign In</span>
                  <span className="bg-black/20 text-white text-[11px] font-mono px-2 py-0.5 rounded ml-0.5 hidden sm:inline">
                    Staff / Student
                  </span>
                </motion.button>
              )}
            </div>
          </div>
        </div>

        {/* Primary Tab Navigation Strip */}
        <div className="border-t border-stone-200/80 bg-[#F8F9FA]/90 backdrop-blur-xs">
          <div className="max-w-7xl mx-auto px-4 sm:px-8">
            <nav
              aria-label="Primary Department Navigation"
              onMouseLeave={() => {
                setHoveredTab(null);
                setSyllabusMenuOpen(false);
              }}
              className="flex flex-wrap xl:flex-nowrap gap-1 overflow-visible py-2.5 items-center"
            >
              {navItems.map((item) => {
                const Icon = item.icon;
                const isActive = activeTab === item.id;
                const isHovered = hoveredTab === item.id;
                const isSyllabus = item.id === 'syllabus';
                return (
                  <div
                    key={item.id}
                    className={`relative ${isSyllabus ? 'group/syllabus' : ''}`}
                    onMouseEnter={() => {
                      setHoveredTab(item.id);
                      if (isSyllabus) setSyllabusMenuOpen(true);
                    }}
                    onMouseLeave={() => {
                      if (isSyllabus) setSyllabusMenuOpen(false);
                    }}
                  >
                    <motion.button
                      type="button"
                      whileHover={{ y: -1 }}
                      whileTap={{ scale: 0.97 }}
                      onClick={() => {
                        if (isSyllabus) {
                          setSyllabusMenuOpen((prev) => !prev);
                          handleSelect(item.id);
                        } else {
                          setSyllabusMenuOpen(false);
                          handleSelect(item.id);
                        }
                      }}
                      aria-current={isActive ? 'page' : undefined}
                      aria-haspopup={isSyllabus ? 'menu' : undefined}
                      aria-expanded={isSyllabus ? syllabusMenuOpen : undefined}
                      className={`group relative cursor-pointer px-2.5 xl:px-3 py-2 rounded-xl text-xs sm:text-[13px] font-semibold whitespace-nowrap transition-colors flex items-center space-x-1.5 z-10 ${
                        isActive
                          ? 'text-white'
                          : 'text-[#374151] hover:text-[#111827]'
                      }`}
                    >
                      {isHovered && !isActive && (
                        <motion.div
                          layoutId="hoverNavTabPill"
                          className="absolute inset-0 bg-[#F4EFEA] border border-[#EADBCE] rounded-xl -z-10"
                          transition={{ type: 'spring', stiffness: 500, damping: 35 }}
                        />
                      )}
                      {isActive && (
                        <motion.div
                          layoutId="activeNavTabPill"
                          className="absolute inset-0 bg-[#D95D39] rounded-xl shadow-sm -z-10"
                          transition={{ type: 'spring', stiffness: 450, damping: 35 }}
                        />
                      )}
                      <Icon
                        className={`w-4 h-4 transition-transform duration-200 ${
                          isActive
                            ? 'text-white scale-105'
                            : 'text-[#4B5563] group-hover:text-[#D95D39] group-hover:scale-110'
                        }`}
                      />
                      <span>{item.label}</span>
                      {isSyllabus && (
                        <ChevronDown
                          className={`w-3.5 h-3.5 transition-transform duration-200 group-hover/syllabus:rotate-180 ${
                            syllabusMenuOpen ? 'rotate-180' : ''
                          } ${isActive ? 'text-white/90' : 'text-[#4B5563] group-hover:text-[#D95D39]'}`}
                        />
                      )}
                    </motion.button>

                    {/* Hover + Click Dropdown Menu for Syllabus Years (2024-25, 2025-26, 2026-27) */}
                    {isSyllabus && (
                      <div
                        role="menu"
                        aria-label="Syllabus Academic Years"
                        className={`absolute left-0 top-full pt-1.5 z-[120] min-w-[245px] transition-all duration-150 ${
                          syllabusMenuOpen
                            ? 'opacity-100 visible translate-y-0 pointer-events-auto'
                            : 'opacity-0 invisible -translate-y-1 pointer-events-none group-hover/syllabus:opacity-100 group-hover/syllabus:visible group-hover/syllabus:translate-y-0 group-hover/syllabus:pointer-events-auto'
                        }`}
                      >
                        <div className="bg-white rounded-2xl border border-stone-200 shadow-2xl p-1.5 space-y-1">
                          <div className="px-3 py-1.5 text-[10px] font-bold uppercase tracking-wider text-stone-400 flex items-center space-x-1.5 border-b border-stone-100">
                            <Calendar className="w-3 h-3 text-[#D95D39]" />
                            <span>Select Syllabus Year</span>
                          </div>
                          {SYLLABUS_PDF_ARCHIVE.map((batch) => {
                            const isSelectedYear =
                              activeTab === 'syllabus' && syllabusAcademicYear === batch.academicYear;
                            return (
                              <button
                                key={batch.academicYear}
                                type="button"
                                role="menuitem"
                                onClick={(e) => {
                                  e.stopPropagation();
                                  setSyllabusMenuOpen(false);
                                  setHoveredTab(null);
                                  if (onSelectSyllabusYear) {
                                    onSelectSyllabusYear(batch.academicYear);
                                  } else {
                                    handleSelect('syllabus');
                                  }
                                }}
                                className={`w-full cursor-pointer text-left px-3 py-2.5 rounded-xl flex items-center justify-between transition-colors ${
                                  isSelectedYear
                                    ? 'bg-[#FCECE8] text-[#C84B28]'
                                    : 'hover:bg-[#F8F9FA] text-[#111827]'
                                }`}
                              >
                                <div>
                                  <div className="text-xs font-bold">{batch.label}</div>
                                  <div className="text-[11px] text-[#4B5563]">
                                    1st – 4th Year Curriculum PDFs
                                  </div>
                                </div>
                                {isSelectedYear && (
                                  <Check className="w-4 h-4 text-[#D95D39] shrink-0" />
                                )}
                              </button>
                            );
                          })}
                        </div>
                      </div>
                    )}
                  </div>
                );
              })}
            </nav>
          </div>
        </div>
      </div>
    </header>
  );
}
