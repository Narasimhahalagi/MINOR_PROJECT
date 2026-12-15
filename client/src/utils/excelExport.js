import * as XLSX from 'xlsx';

/** Trigger a real BIFF8 (.xls) binary Excel file download in the browser. */
export function downloadWorkbookAsXls(workbook, fileName) {
  const safeName = fileName.endsWith('.xls') ? fileName : `${fileName}.xls`;
  XLSX.writeFile(workbook, safeName, { bookType: 'biff8', compression: false });
}

/** Convert a workbook to raw Uint8Array bytes (useful for automated checks). */
export function serializeWorkbookAsXlsBytes(workbook) {
  return new Uint8Array(XLSX.write(workbook, { bookType: 'biff8', type: 'array' }));
}

/** Compute SDMCET Best-2-of-3 IAs (out of 40) from numeric IA scores. */
export function computeBestTwoIa(ia1, ia2, ia3) {
  const nums = [ia1, ia2, ia3].filter((v) => typeof v === 'number' && !Number.isNaN(v));
  if (nums.length === 0) return '-';
  const sorted = [...nums].sort((a, b) => b - a);
  return (sorted[0] ?? 0) + (sorted[1] ?? 0);
}

function asNumeric(val) {
  if (val === null || val === undefined || val === '' || val === '-') return null;
  const num = Number(val);
  return Number.isFinite(num) ? num : null;
}

function setColumnWidths(ws, widths) {
  ws['!cols'] = widths.map((wch) => ({ wch }));
}

/**
 * Build a multi-sheet BIFF8 (.xls) workbook for a single student containing
 * BOTH Attendance and CIE Marks (IA1, IA2, IA3, Best 2 IAs, CTA, Total CIE).
 */
export function buildStudentAcademicWorkbook({
  studentName,
  studentUsn,
  semester = 5,
  mentor = '',
  elective = '',
  attendance,
  marks = [],
  getCourseCredits = () => 3
}) {
  const wb = XLSX.utils.book_new();
  const attCourses = Array.isArray(attendance?.courses) ? attendance.courses : [];
  const marksList = Array.isArray(marks) ? marks : [];

  // Merge unique course codes preserving appearance order
  const byCode = new Map();
  attCourses.forEach((c) => {
    const code = (c.courseCode || '').trim().toUpperCase();
    if (!code) return;
    byCode.set(code, {
      courseCode: code,
      courseName: c.courseName || code,
      credits: c.credits || getCourseCredits(code),
      att: c,
      mark: null
    });
  });

  marksList.forEach((m) => {
    const code = (m.courseCode || '').trim().toUpperCase();
    if (!code) return;
    const prev = byCode.get(code) || {
      courseCode: code,
      courseName: m.courseName || code,
      credits: getCourseCredits(code),
      att: null,
      mark: null
    };
    prev.courseName = prev.courseName || m.courseName || code;
    prev.mark = m;
    byCode.set(code, prev);
  });

  const combinedHeader = [
    ['SDM College of Engineering & Technology (SDMCET), Dharwad'],
    ['Department of Information Science & Engineering — Student Academic Report (Attendance & CIE Marks)'],
    ['Student Name', studentName, 'USN', studentUsn, 'Semester', semester],
    ['Faculty Mentor', mentor || '-', 'Program Elective', elective || '-', 'Overall Attendance', `${attendance?.overallPercentage ?? 0}%`],
    [],
    [
      'Course Code',
      'Course Name',
      'Credits',
      'Attended Classes',
      'Total Conducted',
      'Attendance (%)',
      'Attendance Status',
      'IA-1 (20)',
      'IA-2 (20)',
      'IA-3 (20)',
      'Best 2 IAs (40)',
      'CTA (10)',
      'Total CIE (50)'
    ]
  ];

  const combinedRows = [];
  const attendanceSheetRows = [
    ['SDM College of Engineering & Technology — Student Attendance Summary'],
    ['Student Name', studentName, 'USN', studentUsn, 'Overall Attendance (%)', attendance?.overallPercentage ?? 0],
    [],
    ['Course Code', 'Course Name', 'Credits', 'Attended Classes', 'Total Conducted', 'Attendance (%)', 'Status']
  ];

  const marksSheetRows = [
    ['SDM College of Engineering & Technology — Student CIE Marks Sheet'],
    ['Student Name', studentName, 'USN', studentUsn, 'Scheme', 'Best 2 of 3 IAs (40) + CTA (10) = 50'],
    [],
    ['Course Code', 'Course Name', 'Credits', 'IA-1 (20)', 'IA-2 (20)', 'IA-3 (20)', 'Best 2 IAs (40)', 'CTA (10)', 'Total CIE (50)']
  ];

  Array.from(byCode.values()).forEach((entry) => {
    const att = entry.att;
    const m = entry.mark;

    const attended = att ? att.attended : '-';
    const conducted = att ? att.conducted : '-';
    const pct = att ? att.percentage : '-';
    const attStatus = att ? att.status : '-';

    const ia1 = m ? asNumeric(m.ia1) : null;
    const ia2 = m ? asNumeric(m.ia2) : null;
    const ia3 = m ? asNumeric(m.ia3) : null;
    const best2 = m
      ? (asNumeric(m.bestOfTwoIa) ?? computeBestTwoIa(ia1, ia2, ia3))
      : '-';
    const cta = m ? (asNumeric(m.cta ?? m.assignment) ?? '-') : '-';
    const totalCie = m
      ? (asNumeric(m.totalCie) ?? (typeof best2 === 'number' && typeof cta === 'number' ? best2 + cta : '-'))
      : '-';

    combinedRows.push([
      entry.courseCode,
      entry.courseName,
      entry.credits,
      attended,
      conducted,
      pct,
      attStatus,
      ia1 ?? '-',
      ia2 ?? '-',
      ia3 ?? '-',
      best2,
      cta,
      totalCie
    ]);

    if (att) {
      attendanceSheetRows.push([
        entry.courseCode,
        entry.courseName,
        entry.credits,
        attended,
        conducted,
        pct,
        attStatus
      ]);
    }

    if (m) {
      marksSheetRows.push([
        entry.courseCode,
        entry.courseName,
        entry.credits,
        ia1 ?? '-',
        ia2 ?? '-',
        ia3 ?? '-',
        best2,
        cta,
        totalCie
      ]);
    }
  });

  if (attCourses.length > 0) {
    attendanceSheetRows.push([
      'TOTAL',
      'Overall Semester Attendance',
      '-',
      attendance?.totalAttended ?? 0,
      attendance?.totalConducted ?? 0,
      attendance?.overallPercentage ?? 0,
      (attendance?.overallPercentage ?? 0) >= 75 ? 'Satisfactory' : 'Shortage Warning'
    ]);
  }

  const wsCombined = XLSX.utils.aoa_to_sheet([...combinedHeader, ...combinedRows]);
  setColumnWidths(wsCombined, [14, 38, 9, 16, 16, 15, 20, 11, 11, 11, 16, 10, 15]);
  XLSX.utils.book_append_sheet(wb, wsCombined, 'Attendance & CIE');

  const wsAtt = XLSX.utils.aoa_to_sheet(attendanceSheetRows);
  setColumnWidths(wsAtt, [14, 38, 9, 16, 16, 15, 20]);
  XLSX.utils.book_append_sheet(wb, wsAtt, 'Attendance');

  const wsMarks = XLSX.utils.aoa_to_sheet(marksSheetRows);
  setColumnWidths(wsMarks, [14, 38, 9, 11, 11, 11, 16, 10, 15]);
  XLSX.utils.book_append_sheet(wb, wsMarks, 'CIE Marks');

  return wb;
}

/**
 * Build a BIFF8 (.xls) workbook for faculty exporting all students' Attendance
 * for a single course.
 */
export function buildFacultyAttendanceWorkbook({
  courseCode,
  courseName,
  credits,
  totalConducted,
  averagePct,
  students = []
}) {
  const wb = XLSX.utils.book_new();
  const rows = [
    ['SDMCET Department of ISE — Course Attendance Register'],
    ['Course Code', courseCode, 'Course Name', courseName],
    ['Credits', credits, 'Sessions Conducted', totalConducted, 'Enrolled Students', students.length, 'Class Avg (%)', averagePct],
    [],
    ['Sl No', 'USN', 'Student Name', 'Elective', 'Classes Attended', 'Total Conducted', 'Attendance (%)', 'Eligibility Status', 'Faculty Mentor']
  ];

  students.forEach((st, idx) => {
    rows.push([
      idx + 1,
      st.usn,
      st.fullName || st.name || st.usn,
      st.elective || '-',
      st.attended ?? 0,
      st.conducted ?? totalConducted ?? 0,
      st.percentage ?? 0,
      st.status || '-',
      st.mentorName || st.mentor || '-'
    ]);
  });

  const ws = XLSX.utils.aoa_to_sheet(rows);
  setColumnWidths(ws, [7, 15, 30, 10, 16, 16, 15, 20, 28]);
  XLSX.utils.book_append_sheet(wb, ws, 'Attendance');
  return wb;
}

/**
 * Build a BIFF8 (.xls) workbook for faculty exporting all students' CIE Marks
 * (IA1, IA2, IA3, Best 2 IAs, CTA, Total CIE) for a single course.
 */
export function buildFacultyMarksWorkbook({
  courseCode,
  courseName,
  credits,
  studentMarksRows = []
}) {
  const wb = XLSX.utils.book_new();
  const rows = [
    ['SDMCET Department of ISE — Continuous Internal Evaluation (CIE) Marks Sheet'],
    ['Course Code', courseCode, 'Course Name', courseName, 'Credits', credits],
    ['Evaluation Scheme', 'Best 2 of 3 IAs (Max 40) + CTA (Max 10) = Total CIE (Max 50)'],
    [],
    ['Sl No', 'USN', 'Student Name', 'IA-1 (20)', 'IA-2 (20)', 'IA-3 (20)', 'Best 2 IAs (40)', 'CTA (10)', 'Total CIE (50)']
  ];

  studentMarksRows.forEach((row, idx) => {
    const ia1 = asNumeric(row.ia1);
    const ia2 = asNumeric(row.ia2);
    const ia3 = asNumeric(row.ia3);
    const best2 = asNumeric(row.bestOfTwoIa) ?? computeBestTwoIa(ia1, ia2, ia3);
    const cta = asNumeric(row.cta);
    const total = asNumeric(row.totalCie) ?? (typeof best2 === 'number' && cta !== null ? best2 + cta : '-');

    rows.push([
      idx + 1,
      row.usn,
      row.fullName || row.name || row.usn,
      ia1 ?? '-',
      ia2 ?? '-',
      ia3 ?? '-',
      best2,
      cta ?? '-',
      total
    ]);
  });

  const ws = XLSX.utils.aoa_to_sheet(rows);
  setColumnWidths(ws, [7, 15, 30, 11, 11, 11, 16, 10, 15]);
  XLSX.utils.book_append_sheet(wb, ws, 'CIE Marks');
  return wb;
}
