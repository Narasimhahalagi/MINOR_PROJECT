import React from 'react';
import { motion } from 'framer-motion';
import { 
  GraduationCap, 
  LogOut, 
  ExternalLink 
} from 'lucide-react';
import { SAMPLE_STUDENTS } from '../data/sdmcetData';

export default function DashboardNavbar({ currentUser, onLogout, onViewPublic }) {
  const isStudent = currentUser.role === 'ROLE_STUDENT';
  const isHOD = currentUser.role === 'ROLE_HOD' || (currentUser.username || '').toLowerCase() === 'jagadeesh';

  // Find student metadata if available
  const studentInfo = isStudent
    ? SAMPLE_STUDENTS.find(s => s.usn.toUpperCase() === (currentUser.username || '').toUpperCase()) || SAMPLE_STUDENTS[0]
    : null;

  const mentor = currentUser.mentorName || (studentInfo ? studentInfo.mentor : null);

  return (
    <header className="sticky top-0 z-50 w-full glass-panel border-b border-stone-200 shadow-2xs">
      <div className="max-w-7xl mx-auto px-4 sm:px-8 py-3.5 flex flex-col md:flex-row md:items-center justify-between gap-4">
        
        {/* Left Side: Dedicated Portal Emblem & Role Badge */}
        <div className="flex items-center space-x-3.5">
          <div className="w-10 h-10 rounded-xl bg-[#111827] flex items-center justify-center text-[#D95D39] shadow-sm border border-stone-800">
            <GraduationCap className="w-5 h-5 text-[#D95D39]" />
          </div>

          <div>
            <div className="flex items-center space-x-2">
              <span className="text-[10px] font-bold tracking-wider text-[#C84B28] uppercase bg-[#F4EFEA] px-2 py-0.5 rounded-full border border-[#EADBCE]">
                SDMCET ISE Console
              </span>
              <span className="text-stone-300">•</span>
              <span className="text-[11px] font-semibold text-[#4B5563]">
                {isStudent ? 'Student Workspace' : isHOD ? 'HOD Executive Office' : 'Faculty Workspace'}
              </span>
            </div>
            <h1 className="text-base font-bold text-[#111827] tracking-tight leading-tight mt-0.5 font-['Plus_Jakarta_Sans']">
              {currentUser.fullName || currentUser.username}
            </h1>
          </div>
        </div>

        {/* Center / User Context Tags */}
        <div className="hidden lg:flex items-center space-x-2 text-xs">
          {isStudent ? (
            <>
              <div className="px-3 py-1.5 rounded-xl bg-white border border-stone-200 flex items-center space-x-1.5 shadow-2xs">
                <span className="text-[#4B5563] font-medium">USN:</span>
                <span className="font-mono font-bold text-[#111827]">{currentUser.username}</span>
              </div>
              <div className="px-3 py-1.5 rounded-xl bg-white border border-stone-200 flex items-center space-x-1.5 shadow-2xs">
                <span className="text-[#4B5563] font-medium">Sem:</span>
                <span className="font-semibold text-[#111827]">5th Sem (Sec A)</span>
              </div>
              {mentor && (
                <div className="px-3 py-1.5 rounded-xl bg-[#F4EFEA] border border-[#EADBCE] text-[#111827] flex items-center space-x-1.5 shadow-2xs">
                  <span className="text-[#C84B28] font-medium">Mentor:</span>
                  <span className="font-semibold">{mentor}</span>
                </div>
              )}
            </>
          ) : (
            <>
              <div className="px-3 py-1.5 rounded-xl bg-white border border-stone-200 flex items-center space-x-1.5 shadow-2xs">
                <span className="text-[#4B5563] font-medium">Faculty ID:</span>
                <span className="font-mono font-bold text-[#111827]">{currentUser.username}</span>
              </div>
              <div className="px-3 py-1.5 rounded-xl bg-[#F4EFEA] border border-[#EADBCE] text-[#C84B28] flex items-center space-x-1.5 shadow-2xs">
                <span className="font-semibold">{isHOD ? 'Universal Authority' : 'Assigned Instructor'}</span>
              </div>
            </>
          )}
        </div>

        {/* Right Side Actions: Return to Public Site & Sign Out */}
        <div className="flex items-center space-x-2.5 self-end md:self-center">
          <motion.button
            type="button"
            whileHover={{ scale: 1.03, y: -1 }}
            whileTap={{ scale: 0.97 }}
            onClick={onViewPublic}
            className="cursor-pointer px-4 py-2 rounded-xl text-sm font-semibold text-[#111827] bg-white hover:bg-[#F4EFEA] border border-stone-200 hover:border-[#EADBCE] shadow-2xs transition-all flex items-center space-x-1.5"
            title="Browse public website pages"
          >
            <ExternalLink className="w-4 h-4 text-[#4B5563]" />
            <span>Public Portal</span>
          </motion.button>

          <motion.button
            type="button"
            whileHover={{ scale: 1.03, y: -1 }}
            whileTap={{ scale: 0.97 }}
            onClick={onLogout}
            className="cursor-pointer px-4 py-2 rounded-xl text-sm font-semibold text-[#C84B28] bg-[#F4EFEA] hover:bg-[#EADBCE] border border-[#EADBCE] shadow-2xs transition-all flex items-center space-x-1.5"
            title="Sign out of your session"
          >
            <LogOut className="w-4 h-4 text-[#C84B28]" />
            <span>Sign Out</span>
          </motion.button>
        </div>
      </div>
    </header>
  );
}
