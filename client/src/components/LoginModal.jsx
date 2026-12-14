import React, { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { 
  X, 
  LogIn, 
  Lock, 
  User, 
  GraduationCap, 
  AlertCircle 
} from 'lucide-react';

export default function LoginModal({ isOpen, onClose, onLoginSuccess }) {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [loading, setLoading] = useState(false);
  const [slowWakeup, setSlowWakeup] = useState(false);
  const [error, setError] = useState('');

  useEffect(() => {
    if (!isOpen) return;
    const handleKeyDown = (e) => {
      if (e.key === 'Escape') onClose();
    };
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [isOpen, onClose]);

  useEffect(() => {
    if (!loading) {
      setSlowWakeup(false);
      return;
    }
    const t = setTimeout(() => setSlowWakeup(true), 3500);
    return () => clearTimeout(t);
  }, [loading]);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!username.trim() || !password.trim()) {
      setError('Please enter both your ID and password.');
      return;
    }

    setLoading(true);
    setError('');

    try {
      await onLoginSuccess(username.trim(), password);
      onClose();
    } catch (err) {
      setError(err.message || 'Login failed. Please check your credentials.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <AnimatePresence>
      {isOpen && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4">
          {/* Backdrop */}
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            transition={{ duration: 0.2 }}
            onClick={onClose}
            className="fixed inset-0 bg-black/50 backdrop-blur-xs"
          />

          {/* Modal Container */}
          <motion.div
            initial={{ opacity: 0, scale: 0.95, y: 15 }}
            animate={{ opacity: 1, scale: 1, y: 0 }}
            exit={{ opacity: 0, scale: 0.95, y: 15 }}
            transition={{ type: 'spring', duration: 0.35, bounce: 0.15 }}
            className="relative bg-white rounded-3xl max-w-md w-full shadow-xl border border-stone-200 overflow-hidden z-10"
            onClick={(e) => e.stopPropagation()}
          >
            {/* Header */}
            <div className="relative overflow-hidden bg-[#111827] p-7 text-white">
              {/* Subtle Warm Terracotta Radial Glow */}
              <div className="absolute top-0 right-0 w-44 h-44 bg-[#D95D39]/15 rounded-full blur-2xl pointer-events-none" />

              <button
                type="button"
                onClick={onClose}
                className="absolute top-4 right-4 z-20 cursor-pointer text-stone-300 hover:text-white p-2 rounded-xl hover:bg-white/10 active:scale-95 transition-all"
                aria-label="Close"
              >
                <X className="w-5 h-5 pointer-events-none" />
              </button>

              <div className="relative z-10 flex items-center space-x-3.5 mb-2 pr-12">
                <div className="w-11 h-11 rounded-2xl bg-white/10 border border-white/15 flex items-center justify-center text-[#D95D39] shadow-inner">
                  <GraduationCap className="w-6 h-6 text-[#D95D39]" />
                </div>
                <div>
                  <span className="text-[10px] font-bold text-[#D95D39] tracking-widest uppercase bg-[#F4EFEA] px-2 py-0.5 rounded-full border border-[#D95D39]/20">
                    SDMCET Autonomous
                  </span>
                  <h2 className="text-xl font-extrabold text-white font-['Plus_Jakarta_Sans'] tracking-tight">
                    Academic Sign In
                  </h2>
                </div>
              </div>
              <p className="text-xs text-stone-300 leading-relaxed max-w-sm mt-1">
                Enter your credentials to access your academic dashboard.
              </p>
            </div>

            {/* Modal Body */}
            <div className="p-7 space-y-5 bg-[#F8F9FA]">
              {error && (
                <motion.div
                  initial={{ opacity: 0, y: -8 }}
                  animate={{ opacity: 1, y: 0 }}
                  className="p-3.5 rounded-2xl bg-[#F4EFEA] border border-[#EADBCE] text-[#C84B28] text-xs flex items-center space-x-2.5 shadow-2xs"
                >
                  <AlertCircle className="w-4 h-4 text-[#D95D39] shrink-0" />
                  <span className="font-medium">{error}</span>
                </motion.div>
              )}

              <form onSubmit={handleSubmit} className="space-y-4">
                <div>
                  <label className="block text-xs font-bold text-[#111827] mb-1.5">
                    User ID or Student USN
                  </label>
                  <div className="relative group">
                    <User className="w-4 h-4 text-stone-400 group-focus-within:text-[#D95D39] absolute left-3.5 top-1/2 -translate-y-1/2 transition-colors" />
                    <input
                      type="text"
                      value={username}
                      onChange={(e) => setUsername(e.target.value)}
                      placeholder="e.g. 2SD24IS001 or anita / jagadeesh"
                      className="w-full pl-10 pr-4 py-2.5 rounded-2xl border border-stone-200 bg-white text-sm text-[#111827] focus:outline-none focus:ring-2 focus:ring-[#D95D39]/20 focus:border-[#D95D39] transition-all font-mono shadow-2xs"
                      required
                    />
                  </div>
                  <p className="text-[10px] text-[#4B5563] mt-1">Students enter USN; Faculty enter Staff ID (first name, e.g. anita, jagadeesh).</p>
                </div>

                <div>
                  <label className="block text-xs font-bold text-[#111827] mb-1.5">
                    Password
                  </label>
                  <div className="relative group">
                    <Lock className="w-4 h-4 text-stone-400 group-focus-within:text-[#D95D39] absolute left-3.5 top-1/2 -translate-y-1/2 transition-colors" />
                    <input
                      type="password"
                      value={password}
                      onChange={(e) => setPassword(e.target.value)}
                      placeholder="Enter your security password"
                      className="w-full pl-10 pr-4 py-2.5 rounded-2xl border border-stone-200 bg-white text-sm text-[#111827] focus:outline-none focus:ring-2 focus:ring-[#D95D39]/20 focus:border-[#D95D39] transition-all shadow-2xs"
                      required
                    />
                  </div>
                </div>

                <div className="pt-2">
                  <motion.button
                    whileHover={{ scale: 1.01 }}
                    whileTap={{ scale: 0.98 }}
                    type="submit"
                    disabled={loading}
                    className="w-full bg-[#D95D39] hover:bg-[#C84B28] active:bg-[#B83E1D] text-white font-semibold py-3 rounded-2xl transition-all shadow-sm flex items-center justify-center space-x-2 text-sm disabled:opacity-50"
                  >
                    {loading ? (
                      <>
                        <span className="inline-block w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin" />
                        <span>{slowWakeup ? 'Waking up server...' : 'Signing In...'}</span>
                      </>
                    ) : (
                      <>
                        <LogIn className="w-4 h-4 text-white" />
                        <span>Sign In</span>
                      </>
                    )}
                  </motion.button>
                  {loading && slowWakeup && (
                    <p className="text-[11px] text-[#4B5563] text-center mt-2">
                      Cloud backend is waking up from idle sleep (~30–45s first time). Please wait...
                    </p>
                  )}
                </div>
              </form>
            </div>
          </motion.div>
        </div>
      )}
    </AnimatePresence>
  );
}
