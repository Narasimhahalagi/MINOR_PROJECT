import React from 'react';
import { 
  Mail, 
  Phone, 
  MapPin, 
  ShieldCheck, 
  GraduationCap, 
  CheckCircle2,
  ArrowUpRight
} from 'lucide-react';
import { DEPARTMENT_INFO } from '../data/sdmcetData';

export default function Footer({ onSelectTab }) {
  return (
    <footer className="relative bg-[#111827] text-stone-300 border-t border-stone-800 pt-16 pb-12 mt-20 overflow-hidden">
      {/* Subtle ambient glow in footer */}
      <div className="absolute top-0 right-1/4 w-96 h-96 bg-[#D95D39]/5 rounded-full blur-3xl pointer-events-none" />

      <div className="relative max-w-7xl mx-auto px-4 sm:px-8">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-10 pb-12 border-b border-stone-800 text-sm">
          
          {/* Department Column */}
          <div className="md:col-span-2 space-y-4">
            <div className="flex items-center space-x-3.5">
              <div className="w-11 h-11 rounded-2xl bg-stone-800 border border-stone-700 flex items-center justify-center text-[#D95D39] font-bold shadow-md">
                <GraduationCap className="w-6 h-6 text-[#D95D39]" />
              </div>
              <div>
                <h3 className="font-bold text-white text-base font-['Plus_Jakarta_Sans'] tracking-tight">
                  Department of Information Science & Engineering
                </h3>
                <p className="text-xs text-stone-400 font-medium">{DEPARTMENT_INFO.institution}</p>
              </div>
            </div>
            
            <p className="text-stone-400 text-xs leading-relaxed max-w-lg">
              Committed to imparting world-class technical education, rigorous ethical values, and deep problem-solving skills across Computer Networks, Applied AI, Cloud Computing, and Cybersecurity under autonomous VTU guidelines.
            </p>

            <div className="flex flex-wrap gap-2 pt-1">
              <span className="inline-flex items-center space-x-1.5 bg-white/10 text-stone-200 border border-white/15 px-2.5 py-1 rounded-full text-[11px] font-medium">
                <ShieldCheck className="w-3.5 h-3.5 text-[#D95D39]" />
                <span>Autonomous VTU Belagavi</span>
              </span>
              <span className="inline-flex items-center space-x-1.5 bg-white/10 text-stone-200 border border-white/15 px-2.5 py-1 rounded-full text-[11px] font-medium">
                <CheckCircle2 className="w-3.5 h-3.5 text-[#D95D39]" />
                <span>Tier-1 NBA Accredited</span>
              </span>
              <span className="inline-flex items-center space-x-1.5 bg-white/10 text-stone-200 border border-white/15 px-2.5 py-1 rounded-full text-[11px] font-medium">
                <CheckCircle2 className="w-3.5 h-3.5 text-[#D95D39]" />
                <span>NAAC 'A' Grade</span>
              </span>
            </div>
          </div>

          {/* Quick Academic Navigation */}
          <div className="space-y-3.5">
            <h4 className="text-xs font-bold text-[#D95D39] uppercase tracking-widest font-['Plus_Jakarta_Sans']">
              Department Portal
            </h4>
            <ul className="space-y-2 text-xs text-stone-400">
              {[
                { id: 'overview', label: 'Overview & Highlights' },
                { id: 'vision-mission', label: 'Vision & Mission' },
                { id: 'peos-pos', label: 'PEOs, POs & PSOs' },
                { id: 'faculty', label: 'Faculty Directory' },
                { id: 'syllabus', label: 'Syllabus & Timetable' },
                { id: 'placements', label: 'Placements & Statistics' },
                { id: 'communities', label: 'Department Communities' },
                { id: 'gallery', label: 'Activities & Gallery' }
              ].map((nav) => (
                <li key={nav.id}>
                  <button 
                    onClick={() => {
                      onSelectTab(nav.id);
                      window.scrollTo({ top: 0, behavior: 'smooth' });
                    }} 
                    className="hover:text-white flex items-center space-x-1 group transition-colors"
                  >
                    <span className="group-hover:translate-x-0.5 transition-transform">{nav.label}</span>
                  </button>
                </li>
              ))}
            </ul>
          </div>

          {/* Contact & Campus Info */}
          <div className="space-y-3.5 text-xs text-stone-400">
            <h4 className="text-xs font-bold text-[#D95D39] uppercase tracking-widest font-['Plus_Jakarta_Sans']">
              Contact & Location
            </h4>
            <div className="flex items-start space-x-2.5">
              <MapPin className="w-4 h-4 text-[#D95D39] shrink-0 mt-0.5" />
              <span className="leading-relaxed">{DEPARTMENT_INFO.campusAddress}</span>
            </div>
            <div className="flex items-center space-x-2.5">
              <Phone className="w-4 h-4 text-[#D95D39] shrink-0" />
              <span>{DEPARTMENT_INFO.phone}</span>
            </div>
            <div className="flex items-center space-x-2.5">
              <Mail className="w-4 h-4 text-[#D95D39] shrink-0" />
              <span>{DEPARTMENT_INFO.email}</span>
            </div>
            <div className="pt-2">
              <a
                href={DEPARTMENT_INFO.website}
                target="_blank"
                rel="noreferrer"
                className="inline-flex items-center space-x-1.5 text-xs text-[#D95D39] hover:text-[#C84B28] font-semibold group"
              >
                <span>Visit Main SDMCET Website</span>
                <ArrowUpRight className="w-3.5 h-3.5 group-hover:translate-x-0.5 group-hover:-translate-y-0.5 transition-transform" />
              </a>
            </div>
          </div>
        </div>

        {/* Bottom Attribution */}
        <div className="pt-8 flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-stone-500">
          <div>
            © {new Date().getFullYear()} Department of Information Science & Engineering, SDMCET Dharwad. All rights reserved.
          </div>
          <div className="flex items-center space-x-4 text-stone-400 text-[11px]">
            <span>VTU Autonomous Scheme 2026-27</span>
            <span>•</span>
            <span>AICTE Approved</span>
            <span>•</span>
            <span className="text-stone-300 font-medium">B.E. Information Science</span>
          </div>
        </div>
      </div>
    </footer>
  );
}
