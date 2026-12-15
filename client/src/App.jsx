import React, { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import Navbar from './components/Navbar';
import DashboardNavbar from './components/DashboardNavbar';
import Footer from './components/Footer';
import PublicShowcase from './components/PublicShowcase';
import FacultyDashboard from './components/FacultyDashboard';
import StudentDashboard from './components/StudentDashboard';
import LoginModal from './components/LoginModal';
import api from './services/api';
import { Lock, ArrowLeft } from 'lucide-react';

export default function App() {
  const [activeTab, setActiveTab] = useState('overview');
  const [syllabusAcademicYear, setSyllabusAcademicYear] = useState('2026-27');
  const [currentUser, setCurrentUser] = useState(null);
  const [isLoginOpen, setIsLoginOpen] = useState(false);
  const [announcements, setAnnouncements] = useState([]);

  useEffect(() => {
    // Check if user is logged in
    const user = api.getCurrentUser();
    if (user) {
      setCurrentUser(user);
    }
    api.warmUpBackend();
    loadAnnouncements();

    const handleAuthExpired = () => {
      setCurrentUser(null);
      setActiveTab('overview');
    };
    window.addEventListener('sdmcet-auth-expired', handleAuthExpired);
    return () => window.removeEventListener('sdmcet-auth-expired', handleAuthExpired);
  }, []);

  const scrollToTop = () => {
    window.scrollTo({ top: 0, left: 0, behavior: 'auto' });
    document.documentElement.scrollTop = 0;
    document.body.scrollTop = 0;
  };

  const handleTabChange = (nextTab) => {
    scrollToTop();
    setActiveTab(nextTab);
  };

  const handleSelectSyllabusYear = (academicYear) => {
    if (academicYear) {
      setSyllabusAcademicYear(academicYear);
    }
    scrollToTop();
    setActiveTab('syllabus');
  };

  useEffect(() => {
    scrollToTop();
    if (activeTab === 'overview') {
      loadAnnouncements();
    }
  }, [activeTab]);

  const loadAnnouncements = async () => {
    try {
      const data = await api.getAnnouncements();
      setAnnouncements(data);
    } catch (_) {}
  };

  const handleLoginSuccess = async (username, password) => {
    const userData = await api.login(username, password);
    setCurrentUser(userData);
    setActiveTab('dashboard');
  };

  const handleLogout = () => {
    api.logout();
    setCurrentUser(null);
    setActiveTab('overview');
  };

  const isViewingDashboard = activeTab === 'dashboard' && currentUser;

  return (
    <div className="min-h-screen flex flex-col bg-[#F8F9FA] bg-dot-pattern text-[#111827] selection:bg-[#FCECE8] selection:text-[#C84B28]">
      
      {/* ============================================================ */}
      {/* NAVIGATION ARCHITECTURE:                                      */}
      {/* Post-Login Isolation Rule:                                   */}
      {/* - On Dashboard: Render dedicated DashboardNavbar (Zero public navbar) */}
      {/* - On Public Pages: Render public Navbar                       */}
      {/* ============================================================ */}
      {isViewingDashboard ? (
        <DashboardNavbar
          currentUser={currentUser}
          onLogout={handleLogout}
          onViewPublic={() => handleTabChange('overview')}
        />
      ) : (
        <>
          {/* If a logged-in user is previewing public pages, show a sleek switcher banner */}
          {currentUser && (
            <div className="bg-[#111827] text-white px-4 sm:px-8 py-2 text-xs flex items-center justify-between border-b border-stone-800">
              <div className="flex items-center space-x-2">
                <span className="w-2 h-2 rounded-full bg-[#D95D39]"></span>
                <span className="text-stone-300">
                  Signed in as <strong className="text-white font-medium">{currentUser.fullName || currentUser.username}</strong> ({currentUser.role === 'ROLE_STUDENT' ? 'Student' : 'Faculty'})
                </span>
              </div>
              <button
                onClick={() => handleTabChange('dashboard')}
                className="cursor-pointer bg-[#D95D39] hover:bg-[#C84B28] text-white text-xs font-semibold px-3 py-1 rounded-lg transition-colors flex items-center space-x-1.5"
              >
                <ArrowLeft className="w-3.5 h-3.5" />
                <span>Return to My Dashboard</span>
              </button>
            </div>
          )}
          <Navbar
            activeTab={activeTab}
            setActiveTab={handleTabChange}
            currentUser={currentUser}
            onOpenLogin={() => setIsLoginOpen(true)}
            onLogout={handleLogout}
            syllabusAcademicYear={syllabusAcademicYear}
            onSelectSyllabusYear={handleSelectSyllabusYear}
          />
        </>
      )}

      {/* Main Content Viewport with Animated Transitions */}
      <main className="flex-1 max-w-7xl w-full mx-auto px-4 sm:px-8 py-8">
        <AnimatePresence mode="wait" onExitComplete={scrollToTop}>
          {activeTab === 'dashboard' ? (
            currentUser ? (
              <motion.div
                key="authenticated-dashboard"
                initial={{ opacity: 0, y: 12 }}
                animate={{ opacity: 1, y: 0 }}
                exit={{ opacity: 0, y: -12 }}
                transition={{ duration: 0.3 }}
              >
                {currentUser.role === 'ROLE_STUDENT' ? (
                  <StudentDashboard currentUser={currentUser} />
                ) : (
                  <FacultyDashboard currentUser={currentUser} onAnnouncementsChange={loadAnnouncements} />
                )}
              </motion.div>
            ) : (
              <motion.div
                key="unauthenticated-dashboard"
                initial={{ opacity: 0, scale: 0.96 }}
                animate={{ opacity: 1, scale: 1 }}
                exit={{ opacity: 0, scale: 0.96 }}
                transition={{ duration: 0.3 }}
                className="bg-white rounded-3xl p-10 text-center border border-stone-200 max-w-lg mx-auto space-y-4 my-12 card-elevation"
              >
                <div className="w-12 h-12 rounded-2xl bg-[#F4EFEA] text-[#111827] font-bold flex items-center justify-center mx-auto border border-[#EADBCE]">
                  <Lock className="w-6 h-6 text-[#D95D39]" />
                </div>
                <h3 className="text-lg font-bold text-[#111827] font-['Plus_Jakarta_Sans']">Portal Authentication Required</h3>
                <p className="text-xs text-[#4B5563] leading-relaxed">
                  Please sign in with your SDMCET Student USN (e.g. 2SD24IS001) or Faculty Staff ID (first name, e.g. jagadeesh, anita, arati, varsha) to access attendance registers, CIE marks, notes, and academic portals.
                </p>
                <motion.button
                  whileHover={{ scale: 1.02 }}
                  whileTap={{ scale: 0.98 }}
                  onClick={() => setIsLoginOpen(true)}
                  className="bg-[#D95D39] hover:bg-[#C84B28] text-white font-semibold text-xs px-6 py-2.5 rounded-xl shadow-xs transition-colors"
                >
                  Open Sign In Portal
                </motion.button>
              </motion.div>
            )
          ) : (
            <motion.div
              key={activeTab}
              initial={{ opacity: 0, y: 12 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -12 }}
              transition={{ duration: 0.22 }}
            >
              <PublicShowcase
                activeTab={activeTab}
                setActiveTab={handleTabChange}
                onOpenLogin={() => setIsLoginOpen(true)}
                announcements={announcements}
                syllabusAcademicYear={syllabusAcademicYear}
                onSelectSyllabusYear={handleSelectSyllabusYear}
              />
            </motion.div>
          )}
        </AnimatePresence>
      </main>

      {/* Render Department Footer only on public pages, or minimal copyright strip on dashboard */}
      {isViewingDashboard ? (
        <footer className="py-6 border-t border-stone-200 text-center text-xs text-[#4B5563]">
          <p>© {new Date().getFullYear()} Department of Information Science & Engineering, SDMCET Dharwad. Autonomous Academic Console.</p>
        </footer>
      ) : (
        <Footer onSelectTab={(tab) => handleTabChange(tab)} />
      )}

      {/* Unified Login Modal */}
      <LoginModal
        isOpen={isLoginOpen}
        onClose={() => setIsLoginOpen(false)}
        onLoginSuccess={handleLoginSuccess}
      />
    </div>
  );
}
