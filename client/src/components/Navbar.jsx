import React from 'react';
import { motion } from 'framer-motion';
import { 
  GraduationCap, 
  Building2, 
  LogIn, 
  BookOpen, 
  Users, 
  Target, 
  Layers,
  Award,
  LayoutDashboard,
  Briefcase
} from 'lucide-react';
import { DEPARTMENT_INFO } from '../data/sdmcetData';

export default function Navbar({ activeTab, setActiveTab, currentUser, onOpenLogin }) {
  const isOverview = activeTab === 'overview';

  const navItems = [
    { id: 'overview', label: 'Overview', icon: Building2 },
    { id: 'vision-mission', label: 'Vision & Mission', icon: Target },
    { id: 'peos-pos', label: 'PEOs & POs', icon: Award },
    { id: 'faculty', label: 'Faculty Directory', icon: Users },
    { id: 'syllabus', label: 'Syllabus & Timetable', icon: BookOpen },
    { id: 'facilities', label: 'Laboratories & Labs', icon: Layers },
    { id: 'placements', label: 'Placements', icon: Briefcase }
  ];

  return (
    <header className="sticky top-0 z-50 w-full transition-all duration-300">
      {/* Main Navigation Bar - Spacious, Taller & Airy */}
      <div className="glass-panel border-b border-stone-200 shadow-2xs">
        <div className={`max-w-7xl mx-auto px-4 sm:px-8 transition-all duration-300 ${isOverview ? 'py-5 sm:py-6' : 'py-4'}`}>
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
            
            {/* Brand Area */}
            <motion.div 
              whileHover={{ scale: 1.01 }}
              className="flex items-center space-x-3.5 cursor-pointer select-none"
              onClick={() => setActiveTab('overview')}
            >
              {/* Emblem Badge with Terracotta Accent */}
              <div className="w-11 h-11 rounded-xl bg-[#111827] flex items-center justify-center text-[#D95D39] font-extrabold shadow-sm border border-stone-800 shrink-0">
                <GraduationCap className="w-6 h-6 text-[#D95D39]" />
              </div>

              {/* Department Header Branding:
                  HOME/OVERVIEW ONLY RULE:
                  Full Department Title and Program Subtitle ONLY show on Overview / Homepage!
                  On all other internal public pages, they are hidden to eliminate clutter. */}
              {isOverview ? (
                <div>
                  <div className="flex items-center space-x-2">
                    <span className="text-[10px] font-bold tracking-widest text-[#C84B28] uppercase bg-[#F4EFEA] px-2.5 py-0.5 rounded-full border border-[#EADBCE]">
                      {DEPARTMENT_INFO.institution}
                    </span>
                  </div>
                  <h1 className="text-base sm:text-lg font-extrabold text-[#111827] tracking-tight leading-tight mt-1 font-['Plus_Jakarta_Sans']">
                    Department of Information Science & Engineering
                  </h1>
                  <p className="text-[11px] text-[#4B5563] hidden sm:block tracking-normal mt-0.5">
                    Autonomous B.E. Program in Contemporary Computing, AI & Cybersecurity
                  </p>
                </div>
              ) : (
                <div className="flex items-center space-x-2.5">
                  <div>
                    <span className="text-sm font-extrabold text-[#111827] tracking-tight font-['Plus_Jakarta_Sans'] block">
                      SDMCET <span className="text-[#D95D39]">ISE</span>
                    </span>
                    <span className="text-[10px] text-[#4B5563] font-medium block">
                      Autonomous VTU Belagavi
                    </span>
                  </div>
                  <span className="text-stone-300 font-light">/</span>
                  <span className="text-xs font-semibold text-[#111827] bg-[#F4EFEA] px-2.5 py-1 rounded-lg border border-[#EADBCE]">
                    {navItems.find(n => n.id === activeTab)?.label || 'Department Portal'}
                  </span>
                </div>
              )}
            </motion.div>

            {/* Right Side: Sign In / Session Access */}
            <div className="flex items-center space-x-2.5 self-end md:self-center">
              {currentUser ? (
                <motion.button
                  whileHover={{ scale: 1.02 }}
                  whileTap={{ scale: 0.98 }}
                  onClick={() => setActiveTab('dashboard')}
                  className="bg-[#D95D39] hover:bg-[#C84B28] text-white text-xs font-semibold px-4 py-2.5 rounded-xl shadow-sm transition-all flex items-center space-x-2"
                >
                  <LayoutDashboard className="w-3.5 h-3.5 text-white" />
                  <span>Return to My Dashboard</span>
                  <span className="bg-black/20 text-white text-[10px] font-mono px-1.5 py-0.5 rounded ml-1">
                    {currentUser.username}
                  </span>
                </motion.button>
              ) : (
                <motion.button
                  whileHover={{ scale: 1.02 }}
                  whileTap={{ scale: 0.98 }}
                  onClick={onOpenLogin}
                  className="bg-[#D95D39] hover:bg-[#C84B28] text-white text-xs font-semibold px-4 sm:px-5 py-2.5 rounded-xl transition-all shadow-sm flex items-center space-x-2"
                >
                  <LogIn className="w-3.5 h-3.5 text-white" />
                  <span>Portal Sign In</span>
                  <span className="bg-black/20 text-white text-[10px] font-mono px-1.5 py-0.5 rounded ml-0.5 hidden sm:inline">
                    Staff / Student
                  </span>
                </motion.button>
              )}
            </div>
          </div>
        </div>

        {/* Primary Tab Navigation Strip */}
        <div className="border-t border-stone-200/80 bg-[#F8F9FA]/80 backdrop-blur-xs">
          <div className="max-w-7xl mx-auto px-4 sm:px-8">
            <nav className="flex space-x-1 sm:space-x-2 overflow-x-auto py-2.5 scrollbar-none items-center">
              {navItems.map((item) => {
                const Icon = item.icon;
                const isActive = activeTab === item.id;
                return (
                  <button
                    key={item.id}
                    onClick={() => setActiveTab(item.id)}
                    className={`relative px-4 py-2 rounded-xl text-xs font-medium whitespace-nowrap transition-colors flex items-center space-x-2 z-10 ${
                      isActive
                        ? 'text-white font-semibold'
                        : 'text-[#4B5563] hover:text-[#111827] hover:bg-[#F4EFEA]'
                    }`}
                  >
                    {isActive && (
                      <motion.div
                        layoutId="activeNavTabPill"
                        className="absolute inset-0 bg-[#D95D39] rounded-xl shadow-xs -z-10"
                        transition={{ type: 'spring', stiffness: 450, damping: 35 }}
                      />
                    )}
                    <Icon className={`w-3.5 h-3.5 ${isActive ? 'text-white' : 'text-[#4B5563]'}`} />
                    <span>{item.label}</span>
                  </button>
                );
              })}
            </nav>
          </div>
        </div>
      </div>
    </header>
  );
}
