package com.sdmcet.ise.config;

import com.sdmcet.ise.model.*;
import com.sdmcet.ise.repository.*;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.boot.CommandLineRunner;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Component;

import java.time.LocalDate;
import java.util.*;

@Component
@RequiredArgsConstructor
@Slf4j
public class DataSeeder implements CommandLineRunner {

    private final UserRepository userRepository;
    private final FacultyProfileRepository facultyProfileRepository;
    private final StudentProfileRepository studentProfileRepository;
    private final AnnouncementRepository announcementRepository;
    private final ResourceRepository resourceRepository;
    private final AttendanceRecordRepository attendanceRecordRepository;
    private final CieMarkRepository cieMarkRepository;
    private final CourseFeedbackRepository feedbackRepository;
    private final PasswordEncoder passwordEncoder;
    private final org.springframework.jdbc.core.JdbcTemplate jdbcTemplate;

    @Override
    public void run(String... args) {
        if (userRepository.count() == 0) {
            log.info("Initializing SDMCET ISE Department database with verified student and faculty accounts...");
            // Seed Real SDMCET Faculty (Staff ID = first name, e.g. jagadeesh, arati, varsha - default pass 'a')
            seedFaculty();

            // Seed 69 Students from PDF (skip 32, exact mentorship from image, ADS/HCI elective split - default pass 'a')
            seedStudents();
        } else {
            log.info("SDMCET ISE Users and Profiles already initialized ({} users exist).", userRepository.count());
            migrateLegacyFacultyUsernames();
        }

        // Preserve uploaded notes/lab manuals across restarts (do not wipe real teacher uploads)
        log.info("Notes and study materials repository active ({} files stored).", resourceRepository.count());

        // Seed credit-based attendance and CIE marks only when empty so dynamic faculty edits are never wiped
        if (attendanceRecordRepository.count() == 0 || cieMarkRepository.count() == 0) {
            log.info("Initializing credit-based attendance and CIE marks tables...");
            if (attendanceRecordRepository.count() == 0) {
                seedAttendance();
            }
            if (cieMarkRepository.count() == 0) {
                seedCieMarks();
            }
        } else {
            log.info("Credit-based attendance and distinct CIE marks verified ({} attendance, {} marks). Preserving dynamic faculty edits.",
                    attendanceRecordRepository.count(), cieMarkRepository.count());
            clearSubQuestionsForOneCreditCourses();
        }

        log.info("SDMCET ISE Department database initialization check complete.");
    }

    private void migrateLegacyFacultyUsernames() {
        Map<String, String> legacyToFirstName = Map.ofEntries(
                Map.entry("jdp", "jagadeesh"),
                Map.entry("isedept01", "jagadeesh"),
                Map.entry("an", "arati"),
                Map.entry("vsh", "varsha"),
                Map.entry("srb", "sangappa"),
                Map.entry("psn", "pushpalatha"),
                Map.entry("db", "deepa"),
                Map.entry("ad", "anita"),
                Map.entry("saj", "sachidanand"),
                Map.entry("rk", "rajashekarappa"),
                Map.entry("pan", "pratibha"),
                Map.entry("tsh", "tanweer")
        );

        int migratedUsers = 0;
        for (Map.Entry<String, String> entry : legacyToFirstName.entrySet()) {
            String legacyId = entry.getKey();
            String firstNameId = entry.getValue();

            Optional<User> legacyUserOpt = userRepository.findByUsernameIgnoreCase(legacyId);
            if (legacyUserOpt.isPresent() && userRepository.findByUsernameIgnoreCase(firstNameId).isEmpty()) {
                User user = legacyUserOpt.get();
                user.setUsername(firstNameId);
                userRepository.save(user);
                facultyProfileRepository.findByUserId(user.getId()).ifPresent(fp -> {
                    fp.setEmployeeId(firstNameId);
                    facultyProfileRepository.save(fp);
                });
                migratedUsers++;
            }

            facultyProfileRepository.findByEmployeeIdIgnoreCase(legacyId).ifPresent(fp -> {
                fp.setEmployeeId(firstNameId);
                facultyProfileRepository.save(fp);
            });
        }

        List<CourseFeedback> feedbackToUpdate = new ArrayList<>();
        for (CourseFeedback fb : feedbackRepository.findAll()) {
            if (fb.getFacultyUsername() != null) {
                String mapped = legacyToFirstName.get(fb.getFacultyUsername().toLowerCase().trim());
                if (mapped != null) {
                    fb.setFacultyUsername(mapped);
                    feedbackToUpdate.add(fb);
                }
            }
        }
        if (!feedbackToUpdate.isEmpty()) {
            feedbackRepository.saveAll(feedbackToUpdate);
        }

        if (migratedUsers > 0 || !feedbackToUpdate.isEmpty()) {
            log.info("Migrated {} faculty account(s) and {} feedback record(s) to first-name Staff IDs.",
                    migratedUsers, feedbackToUpdate.size());
        }
    }

    private void seedFaculty() {
        Object[][] facultyData = {
            {"jagadeesh", "jdpujari@sdmcet.ac.in", "Dr. Jagadeesh Pujari", Role.ROLE_HOD,
             "HOD & Professor", "B.E., M.S, Ph D", "Image Processing, Pattern Recognition, Computer Vision, Machine Learning",
             "31 Years Teaching, 2 Years Industrial", "Image Processing", "IS-101 (HOD Chamber)", "9480 750 607",
             "https://sdmcet.ac.in/wp-content/themes/SDMCET-theme/img/faculty/ise-ug/jagadeesh-pujari.jpg", 42,
             "With three decades of teaching experience. Guided 5 candidates for Ph.D. Currently guiding 8 Ph.D. students. Area of Interest: Image Processing, Pattern Recognition, Computer Vision, Machine learning."},
            {"arati", "arati_nayak@sdmcet.ac.in", "Prof. Arati S. Nayak", Role.ROLE_FACULTY,
             "Assistant Professor", "B.E., M. Tech(CSE)", "Information Security, Computer Networks, Cryptography, Advanced Data Structures (ADS)",
             "10 Years Teaching", "Network Security & Data Structures", "IS-109", "9448 990 011",
             "https://sdmcet.ac.in/wp-content/themes/SDMCET-theme/img/faculty/ise-ug/arati-nayak.jpg", 10,
             "Obtained Bachelor degree from Karnatak University Dharwad and Master degree from VTU Belagavi. Course Instructor for Advanced Data Structures (ADS)."},
            {"varsha", "varsha_jadhav@sdmcet.ac.in", "Dr. Varsha S Jadhav", Role.ROLE_FACULTY,
             "Assistant Professor", "B.E., M. Tech, Ph.D", "Image Processing, Storage Area Networks, Human-Computer Interaction (HCI)",
             "16 Years Teaching", "Image Processing & HCI", "IS-105", "9449 112 233",
             "https://sdmcet.ac.in/wp-content/themes/SDMCET-theme/img/faculty/ise-ug/varsha-jadhav.jpg", 18,
             "Specialized in Storage Area Networks, HCI design, Unix/Linux kernel programming, and Cyber Security. Course Instructor for Human-Computer Interaction (HCI)."},
            {"sangappa", "srbiradar@gmail.com", "Dr. Sangappa Ramachandra Biradar", Role.ROLE_FACULTY,
             "Professor", "B.E., M. Tech, Ph D", "Computer Networks, Internet of Things and Big Data, Project Management",
             "16 Years Teaching", "Computer Networks, IoT, Big Data", "IS-103", "9741 421 201",
             "https://sdmcet.ac.in/wp-content/themes/SDMCET-theme/img/faculty/ise-ug/sr-biradar.jpg", 35,
             "Received 2 Lakhs from VGST, Govt of Karnataka for conducting FDP on Cloud Computing and Big Data. Received International Travel Support from DST, Govt of India."},
            {"pushpalatha", "pushpalata_nikkam@sdmcet.ac.in", "Dr. Pushpalatha S. Nikkam", Role.ROLE_FACULTY,
             "Assistant Professor", "B.E., M. Tech, Ph D(CSE)", "Wireless Sensor Networks, IoT, Mobile Computing",
             "15 Years Teaching", "Sensor Networks, Distributed Systems", "IS-104", "9448 234 567",
             "https://sdmcet.ac.in/wp-content/themes/SDMCET-theme/img/faculty/ise-ug/pushpalata-nikkam.jpg", 28,
             "Obtained Bachelor of Engineering and Master degree from VTU Belagavi. Completed Doctoral degree from JNTUA. Guided several UG and PG projects."},
            {"deepa", "deepa_bendigeri@sdmcet.ac.in", "Dr. Deepa Bendigeri", Role.ROLE_FACULTY,
             "Assistant Professor", "B.E., M. Tech (2nd Rank), Ph D", "Theory of Computation, Algorithms, Optimization",
             "16 Years Teaching", "Algorithms & Automata", "IS-106", "9449 334 455",
             "https://sdmcet.ac.in/wp-content/themes/SDMCET-theme/img/faculty/ise-ug/deepa-bendigeri.jpg", 14,
             "Secured 2nd rank in M.Tech from VTU Belagavi. Completed Ph.D from VTU. Guided numerous UG and PG research projects."},
            {"anita", "anitadixit@sdmcet.ac.in", "Dr. Anita Dixit", Role.ROLE_FACULTY,
             "Assistant Professor", "B.E., M. Tech, Ph D(CSE)", "Database Management Systems, Data Mining, Image Processing",
             "22 Years Teaching", "Database Systems & Data Mining", "IS-107", "9449 556 677",
             "https://sdmcet.ac.in/wp-content/themes/SDMCET-theme/img/faculty/ise-ug/anita-dixit.jpg", 25,
             "Serving as Assistant Professor in ISE since 2009. Completed Ph.D from JNTUA. Holds two registered patents and over seven international journal papers."},
            {"sachidanand", "sachidanandjoshi@sdmcet.ac.in", "Dr. Sachidanand S. Joshi", Role.ROLE_FACULTY,
             "Assistant Professor", "B.E., M. Tech, Ph D(CSE)", "Full-Stack Development, Cloud Systems, Research Methodology (RM & IPR)",
             "11 Years Teaching", "Research Methodology & Web Technologies", "IS-108", "9449 778 899",
             "https://sdmcet.ac.in/wp-content/themes/SDMCET-theme/img/faculty/ise-ug/sachidananda-joshi.jpg", 15,
             "Obtained B.E. and M.Tech from VTU Belagavi. Completed Ph.D from VTU. Course Instructor for Research Methodology and IPR (22URMK506) and DBMS Lab."},
            {"rajashekarappa", "rajashekarappa@sdmcet.ac.in", "Dr. Rajashekarappa", Role.ROLE_FACULTY,
             "Assistant Professor", "B.E., M.Tech (RVCE), Ph.D (Jain Univ)", "Network Security, Big Data Analytics, Cloud Computing",
             "14 Years Teaching", "Network Security & Big Data", "IS-110", "9480 123 456",
             "https://sdmcet.ac.in/wp-content/themes/SDMCET-theme/img/faculty/ise-ug/rajashekarappa.jpg", 30,
             "Senior Member IEEE, I2OR Outstanding Researcher Award winner. Deputy Counselor of SDMCET IEEE Student Branch."},
            {"pratibha", "pratibha@sdmcet.ac.in", "Prof. Pratibha A. Nadiger", Role.ROLE_FACULTY,
             "Assistant Professor", "B.E.(ISE), M.Tech.(CSE)", "Data Structures, Machine Learning, Python Programming, Java",
             "2 Years Teaching, 2 Years Industrial", "Data Structures & Java", "IS-111", "9164 717 490",
             "https://sdmcet.ac.in/wp-content/themes/SDMCET-theme/img/faculty/ise-ug/pratibha-badiger.jpg", 6,
             "Alumna of SDMCET. Industry experience in enterprise software before joining academia. Faculty advisor for departmental student technical club."},
            {"tanweer", "tanweer.ahmed.j@gmail.com", "Prof. Tanweer Ahmed", Role.ROLE_FACULTY,
             "Senior Lecturer", "MCA, Ph D", "Graph Theory, Discrete Mathematics, Environmental Studies (ES)",
             "18 Years Teaching", "Environmental Studies & Discrete Mathematics", "IS-112", "9964 988 973",
             "https://sdmcet.ac.in/wp-content/themes/SDMCET-theme/img/faculty/ise-ug/tanweer-ahmed.jpg", 12,
             "Masters from Karnatak University Dharwad. Course Instructor for Environmental Studies (22UESK507). Regular contributor to social causes."},
        };

        for (Object[] f : facultyData) {
            String username = (String) f[0];
            String email = (String) f[1];
            String name = (String) f[2];
            Role role = (Role) f[3];

            User user = userRepository.save(User.builder()
                    .username(username)
                    .password(passwordEncoder.encode("a"))
                    .fullName(name)
                    .email(email)
                    .phone((String) f[10])
                    .role(role)
                    .build());

            facultyProfileRepository.save(FacultyProfile.builder()
                    .user(user)
                    .employeeId(username)
                    .designation((String) f[4])
                    .qualification((String) f[5])
                    .specialization((String) f[6])
                    .experience((String) f[7])
                    .areaOfExpertise((String) f[8])
                    .cabin((String) f[9])
                    .imageUrl((String) f[11])
                    .publicationsCount((Integer) f[12])
                    .about((String) f[13])
                    .build());
        }
    }

    private void seedStudents() {
        Object[][] studentData = {
            {"2SD24IS001", "ADITYA LAMANI", "2sd24is001@sdmcet.ac.in", "Dr. Jagadeesh Pujari", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD24IS002", "AMIT UMESH KARAMUDI", "2sd24is002@sdmcet.ac.in", "Prof. Pratibha A. Nadiger", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD24IS003", "ANANYA PAVATE", "2sd24is003@sdmcet.ac.in", "Prof. Arati S. Nayak", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS004", "ANUSHA B SHINGANAMALLI", "2sd24is004@sdmcet.ac.in", "Dr. Jagadeesh Pujari", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS005", "ANUSHA M PENTED", "2sd24is005@sdmcet.ac.in", "Dr. Jagadeesh Pujari", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD24IS006", "ARPITA NADAGADDI", "2sd24is006@sdmcet.ac.in", "Dr. Jagadeesh Pujari", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD24IS007", "BASAVARAJESHWARI VEERANNA GADAGI", "2sd24is007@sdmcet.ac.in", "Dr. Jagadeesh Pujari", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD24IS008", "BHAGYALAXMI", "2sd24is008@sdmcet.ac.in", "Prof. Pratibha A. Nadiger", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD24IS009", "CHANDRASHEKAR JAHAGIRDAR", "2sd24is009@sdmcet.ac.in", "Dr. Sangappa Ramachandra Biradar", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS010", "G P LEKHANA", "2sd24is010@sdmcet.ac.in", "Dr. Sangappa Ramachandra Biradar", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD24IS011", "HARSHVARDHAN DESAI", "2sd24is011@sdmcet.ac.in", "Dr. Sangappa Ramachandra Biradar", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD24IS012", "HUZAIF AHAD", "2sd24is012@sdmcet.ac.in", "Dr. Sangappa Ramachandra Biradar", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS013", "J GNANAVI", "2sd24is013@sdmcet.ac.in", "Dr. Sangappa Ramachandra Biradar", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD24IS014", "KRUPA U VIJAPUR", "2sd24is014@sdmcet.ac.in", "Dr. Sangappa Ramachandra Biradar", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD24IS015", "LAXMINARASIMHA CHANNAKESHAVA HALAGI", "2sd24is015@sdmcet.ac.in", "Prof. Arati S. Nayak", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS016", "LIPI G NALWATHWADMATH", "2sd24is016@sdmcet.ac.in", "Prof. Arati S. Nayak", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS017", "MAHADEVI S SABARAD", "2sd24is017@sdmcet.ac.in", "Prof. V.K. Parvati", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS018", "MAHANTESH NIDASESI", "2sd24is018@sdmcet.ac.in", "Prof. V.K. Parvati", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD24IS019", "NANDISH NEELAPPA TEGGINAHALLI", "2sd24is019@sdmcet.ac.in", "Prof. Arati S. Nayak", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD24IS020", "NAYANA M HUNASIKATTI", "2sd24is020@sdmcet.ac.in", "Prof. Pratibha A. Nadiger", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD24IS021", "NIKHILAGOUDA KARIGOUDRA", "2sd24is021@sdmcet.ac.in", "Prof. V.K. Parvati", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS022", "NISCHITA GIRISH HEGDE", "2sd24is022@sdmcet.ac.in", "Prof. V.K. Parvati", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD24IS023", "PAYAL PRABHAKAR SHIROL", "2sd24is023@sdmcet.ac.in", "Dr. Rajashekarappa", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD24IS024", "PRANJAL JAIN K A", "2sd24is024@sdmcet.ac.in", "Prof. V.K. Parvati", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS025", "PRAVEEN NAGAPPA PUJERI", "2sd24is025@sdmcet.ac.in", "Prof. V.K. Parvati", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS026", "PREETHI RAJSHEKHAR HATTIYAVAR", "2sd24is026@sdmcet.ac.in", "Dr. Pushpalatha S. Nikkam", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD24IS027", "RADHIKA TILLIHAL", "2sd24is027@sdmcet.ac.in", "Dr. Sachidanand S. Joshi", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS028", "RAJESHWARI MOOGANUR", "2sd24is028@sdmcet.ac.in", "Dr. Pushpalatha S. Nikkam", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD24IS029", "RAJESHWARI N", "2sd24is029@sdmcet.ac.in", "Dr. Rajashekarappa", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS030", "RAKSHITA P KULKARNI", "2sd24is030@sdmcet.ac.in", "Prof. Arati S. Nayak", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS031", "RIDHISHA RAMESH KADAM", "2sd24is031@sdmcet.ac.in", "Dr. Pushpalatha S. Nikkam", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD24IS033", "RITIKA R RAYANAGOUDAR", "2sd24is033@sdmcet.ac.in", "Dr. Pushpalatha S. Nikkam", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS034", "ROHIT D MURAGANNAVAR", "2sd24is034@sdmcet.ac.in", "Dr. Pushpalatha S. Nikkam", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD24IS035", "RUBEENA N", "2sd24is035@sdmcet.ac.in", "Dr. Sachidanand S. Joshi", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS036", "SAANVI P RAO", "2sd24is036@sdmcet.ac.in", "Dr. Pushpalatha S. Nikkam", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS037", "SAHANA P SHARANNAVAR", "2sd24is037@sdmcet.ac.in", "Dr. Sachidanand S. Joshi", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS038", "SAHANA R KULKARNI", "2sd24is038@sdmcet.ac.in", "Prof. Pratibha A. Nadiger", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS039", "SAHANA S", "2sd24is039@sdmcet.ac.in", "Dr. Rajashekarappa", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD24IS040", "SAI VARUNI R B", "2sd24is040@sdmcet.ac.in", "Dr. Varsha S Jadhav", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD24IS041", "SANA MULLA", "2sd24is041@sdmcet.ac.in", "Prof. Arati S. Nayak", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS042", "SATVIK S CHINCHOLI", "2sd24is042@sdmcet.ac.in", "Dr. Varsha S Jadhav", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS043", "SEJAL SHET", "2sd24is043@sdmcet.ac.in", "Dr. Varsha S Jadhav", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS044", "SHARATH KUMAR S R", "2sd24is044@sdmcet.ac.in", "Prof. Arati S. Nayak", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD24IS045", "SHRIDHAR MANJUNATH HEGDE", "2sd24is045@sdmcet.ac.in", "Prof. Pratibha A. Nadiger", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS046", "SHRIYA SANTOSH DADDIKAR", "2sd24is046@sdmcet.ac.in", "Dr. Rajashekarappa", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS047", "SHRUSHTI ILKAL", "2sd24is047@sdmcet.ac.in", "Dr. Sachidanand S. Joshi", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS048", "SHRUTI K KADLI", "2sd24is048@sdmcet.ac.in", "Dr. Varsha S Jadhav", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD24IS049", "SOUNDARYA RAJASHEKAR KOPPAD", "2sd24is049@sdmcet.ac.in", "Dr. Anita Dixit", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS050", "SRUJAN SHIVANAGOUDAR", "2sd24is050@sdmcet.ac.in", "Dr. Varsha S Jadhav", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD24IS051", "SUHANI P SHANBHAG", "2sd24is051@sdmcet.ac.in", "Dr. Varsha S Jadhav", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS052", "SUHASINI BASAPPA MUGGANAVAR", "2sd24is052@sdmcet.ac.in", "Dr. Sachidanand S. Joshi", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS053", "SUKANYA BHAJANTRI", "2sd24is053@sdmcet.ac.in", "Dr. Deepa Bendigeri", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS054", "SURABHI G KULKARNI", "2sd24is054@sdmcet.ac.in", "Dr. Deepa Bendigeri", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS055", "SWATI M PAYAKKANAVAR", "2sd24is055@sdmcet.ac.in", "Dr. Deepa Bendigeri", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS056", "SYED MOHAMMEDZAID SYED", "2sd24is056@sdmcet.ac.in", "Dr. Deepa Bendigeri", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD24IS057", "TANUJA BASAGOUDA PATIL", "2sd24is057@sdmcet.ac.in", "Dr. Deepa Bendigeri", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS058", "TANUSHREE HAVERI", "2sd24is058@sdmcet.ac.in", "Dr. Sachidanand S. Joshi", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS059", "TEJASHWINI R PATIL", "2sd24is059@sdmcet.ac.in", "Dr. Deepa Bendigeri", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD24IS060", "TUSHAR S", "2sd24is060@sdmcet.ac.in", "Dr. Rajashekarappa", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD24IS061", "VEDANG BIDKAR", "2sd24is061@sdmcet.ac.in", "Dr. Anita Dixit", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD24IS062", "VRITHIKA HOSAGOUDAR", "2sd24is062@sdmcet.ac.in", "Dr. Anita Dixit", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD24IS063", "YASHWANT R SATTUR", "2sd24is063@sdmcet.ac.in", "Dr. Anita Dixit", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD24IS064", "YOGARAJ V MAHALE", "2sd24is064@sdmcet.ac.in", "Dr. Anita Dixit", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD25IS400", "DISHA ZINGADE", "2sd25is400@sdmcet.ac.in", "Prof. Tanweer Ahmed", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD25IS401", "GANGA VENKAPPA B PATIL", "2sd25is401@sdmcet.ac.in", "Prof. Tanweer Ahmed", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD25IS402", "LAXMI HANAMANT MADAR", "2sd25is402@sdmcet.ac.in", "Dr. Jagadeesh Pujari", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD25IS403", "M K NASIRUDDIN", "2sd25is403@sdmcet.ac.in", "Prof. Arati S. Nayak", "ADS", "22UISE521", "Prof. Arati S. Nayak"},
            {"2SD25IS404", "SAKSHI TUKARAM MALAVI", "2sd25is404@sdmcet.ac.in", "Dr. Varsha S Jadhav", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
            {"2SD25IS405", "SALEEM CHAPPARABAND", "2sd25is405@sdmcet.ac.in", "Dr. Pushpalatha S. Nikkam", "HCI", "22UISE522", "Dr. Varsha S Jadhav"},
        };

        for (Object[] s : studentData) {
            String usn = (String) s[0];
            String name = (String) s[1];
            String email = (String) s[2];
            String mentor = (String) s[3];
            String elective = (String) s[4];
            String elCode = (String) s[5];
            String elTeacher = (String) s[6];

            User user = userRepository.save(User.builder()
                    .username(usn)
                    .password(passwordEncoder.encode("a"))
                    .fullName(name)
                    .email(email)
                    .phone("+91 98450" + (10000 + (int)(Math.random() * 89999)))
                    .role(Role.ROLE_STUDENT)
                    .build());

            studentProfileRepository.save(StudentProfile.builder()
                    .user(user)
                    .usn(usn)
                    .semester(5)
                    .section("A")
                    .cgpa(8.0)
                    .mentorName(mentor)
                    .electiveCourse(elective)
                    .electiveCode(elCode)
                    .electiveTeacher(elTeacher)
                    .build());
        }
    }


    private void seedAttendance() {
        List<StudentProfile> allStudents = studentProfileRepository.findAll();
        allStudents.sort(Comparator.comparing(StudentProfile::getUsn));

        User adUser = userRepository.findByUsername("anita").orElse(null);
        User panUser = userRepository.findByUsername("pratibha").orElse(null);
        User srbUser = userRepository.findByUsername("sangappa").orElse(null);
        User sajUser = userRepository.findByUsername("sachidanand").orElse(null);
        User tshUser = userRepository.findByUsername("tanweer").orElse(null);
        User anUser = userRepository.findByUsername("arati").orElse(null);
        User vshUser = userRepository.findByUsername("varsha").orElse(null);

        // SDMCET 5th Semester Course Catalog with Official Credit Allotment:
        // 1 Credit -> 13 classes | 2 Credits -> 26 classes | 3 Credits -> 39 classes | 4 Credits -> 52 classes
        Object[][] courses = {
            {"22UISC502", "Database Management System", adUser, "ALL", 4},                             // 4 Credits -> 52 Classes
            {"22UISC501", "Programming with Java", panUser, "ALL", 4},                                  // 4 Credits -> 52 Classes
            {"22UISC500", "Project Management and Economics", srbUser, "ALL", 3},                       // 3 Credits -> 39 Classes
            {"22URMK506", "Research Methodology and IPR", sajUser, "ALL", 2},                          // 2 Credits -> 26 Classes
            {"22UESK507", "Environmental Studies", tshUser, "ALL", 1},                                  // 1 Credit  -> 13 Classes
            {"22UISE521", "Advanced Data Structures (ADS)", anUser, "ADS", 4},                          // 4 Credits -> 52 Classes (ADS Cohort)
            {"22UISE522", "Human-Computer Interaction (HCI)", vshUser, "HCI", 4},                      // 4 Credits -> 52 Classes (HCI Cohort)
            {"22UISL503", "Database Management System Laboratory", adUser, "ALL", 1},                 // 1 Credit  -> 13 Classes
            {"22UISL504", "Java Laboratory", panUser, "ALL", 1}                                         // 1 Credit  -> 13 Classes
        };

        List<AttendanceRecord> records = new ArrayList<>();
        LocalDate baseDate = LocalDate.of(2026, 8, 24);

        for (Object[] c : courses) {
            String courseCode = (String) c[0];
            String courseName = (String) c[1];
            User faculty = (User) c[2];
            String track = (String) c[3];
            int credits = (int) c[4];
            int totalClasses = credits * 13;

            for (StudentProfile sp : allStudents) {
                String elective = sp.getElectiveCourse() != null ? sp.getElectiveCourse().toUpperCase() : "ADS";

                // Filter cohort for electives
                if ("ADS".equals(track) && !"ADS".equals(elective)) continue;
                if ("HCI".equals(track) && !"HCI".equals(elective)) continue;

                String usn = sp.getUsn().trim().toUpperCase();

                // Unique deterministic RNG per (studentUsn, subjectCode) pair
                long seed = Objects.hash(usn, courseCode.trim().toUpperCase());
                Random rng = new Random(seed);

                // Vary attendance target percentage realistically across batch
                double roll = rng.nextDouble();
                double targetPct;
                if (roll < 0.28) {
                    // Top tier: > 90% (91% - 100%)
                    targetPct = 91.0 + rng.nextDouble() * 9.0;
                } else if (roll < 0.65) {
                    // Good tier: 80% - 89%
                    targetPct = 80.0 + rng.nextDouble() * 9.9;
                } else if (roll < 0.85) {
                    // Borderline tier: 71% - 79%
                    targetPct = 71.0 + rng.nextDouble() * 8.9;
                } else if (roll < 0.93) {
                    // Shortage tier: 60% - 69%
                    targetPct = 60.0 + rng.nextDouble() * 9.9;
                } else {
                    // Critical shortage: < 50% or < 40% (32% - 48%)
                    targetPct = 32.0 + rng.nextDouble() * 16.0;
                }

                int targetAttended = (int) Math.round((targetPct / 100.0) * totalClasses);
                targetAttended = Math.max(1, Math.min(totalClasses, targetAttended));

                List<Boolean> isPresentList = new ArrayList<>(totalClasses);
                for (int s = 0; s < targetAttended; s++) isPresentList.add(true);
                for (int s = targetAttended; s < totalClasses; s++) isPresentList.add(false);
                Collections.shuffle(isPresentList, rng);

                for (int s = 0; s < totalClasses; s++) {
                    LocalDate sessionDate = baseDate.plusDays((long) s * 2 + (s % 3));
                    String hour = (s % 2 == 0) ? "Hour 1 (09:00 - 10:00 AM)" : "Hour 2 (10:00 - 11:00 AM)";

                    records.add(AttendanceRecord.builder()
                            .courseCode(courseCode)
                            .courseName(courseName)
                            .studentUsn(usn)
                            .sessionDate(sessionDate)
                            .hourPeriod(hour)
                            .isPresent(isPresentList.get(s))
                            .markedBy(faculty)
                            .build());
                }
            }
        }

        java.sql.Timestamp now = java.sql.Timestamp.valueOf(java.time.LocalDateTime.now());
        jdbcTemplate.batchUpdate(
                "INSERT INTO attendance_records " +
                        "(course_code, course_name, student_usn, session_date, hour_period, is_present, marked_by_user_id, created_at) " +
                        "VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                records,
                500,
                (ps, r) -> {
                    ps.setString(1, r.getCourseCode());
                    ps.setString(2, r.getCourseName());
                    ps.setString(3, r.getStudentUsn());
                    ps.setDate(4, java.sql.Date.valueOf(r.getSessionDate()));
                    ps.setString(5, r.getHourPeriod());
                    ps.setBoolean(6, r.isPresent());
                    ps.setObject(7, r.getMarkedBy() != null ? r.getMarkedBy().getId() : null, java.sql.Types.BIGINT);
                    ps.setTimestamp(8, now);
                }
        );
        log.info("Seeded {} credit-based attendance records across courses (13, 26, 39, 52 classes) for SDMCET students.", records.size());
    }

    private void seedCieMarks() {
        List<StudentProfile> allStudents = studentProfileRepository.findAll();
        allStudents.sort(Comparator.comparing(StudentProfile::getUsn));

        String[][] courses = {
            {"22UISC502", "Database Management System", "ALL"},
            {"22UISC501", "Programming with Java", "ALL"},
            {"22UISC500", "Project Management and Economics", "ALL"},
            {"22URMK506", "Research Methodology and IPR", "ALL"},
            {"22UESK507", "Environmental Studies", "ALL"},
            {"22UISE521", "Advanced Data Structures (ADS)", "ADS"},
            {"22UISE522", "Human-Computer Interaction (HCI)", "HCI"},
            {"22UISL503", "Database Management System Laboratory", "ALL"},
            {"22UISL504", "Java Laboratory", "ALL"}
        };

        List<CieMark> marksList = new ArrayList<>();

        for (String[] c : courses) {
            String courseCode = c[0];
            String courseName = c[1];
            String track = c[2];

            for (StudentProfile sp : allStudents) {
                String elective = sp.getElectiveCourse() != null ? sp.getElectiveCourse().toUpperCase() : "ADS";

                if ("ADS".equals(track) && !"ADS".equals(elective)) continue;
                if ("HCI".equals(track) && !"HCI".equals(elective)) continue;

                String usn = sp.getUsn().trim().toUpperCase();

                // Unique deterministic RNG per (studentUsn, subjectCode) for marks
                long markSeed = Objects.hash(usn, courseCode.trim().toUpperCase(), "MARKS");
                Random rng = new Random(markSeed);

                double markRoll = rng.nextDouble();
                int q1a, q1b, q2a, q2b, q3a, q3b;
                int ia2_1a, ia2_1b, ia2_2a, ia2_2b, ia2_3a, ia2_3b;
                int cta;

                if (markRoll < 0.28) {
                    // Top tier: IA1 ~ 18-20, IA2 ~ 18-20, CTA 9-10 (Total CIE ~ 45-50)
                    q1a = 4 + rng.nextInt(2); q1b = 4 + rng.nextInt(2);
                    q2a = 4 + rng.nextInt(2); q2b = 4 + rng.nextInt(2);
                    q3a = 4 + rng.nextInt(2); q3b = 5;
                    ia2_1a = 4 + rng.nextInt(2); ia2_1b = 4 + rng.nextInt(2);
                    ia2_2a = 4 + rng.nextInt(2); ia2_2b = 4 + rng.nextInt(2);
                    ia2_3a = 4 + rng.nextInt(2); ia2_3b = 5;
                    cta = 9 + rng.nextInt(2);
                } else if (markRoll < 0.65) {
                    // Good tier: IA1 ~ 15-17, IA2 ~ 15-17, CTA 8-9 (Total CIE ~ 38-43)
                    q1a = 3 + rng.nextInt(3); q1b = 3 + rng.nextInt(3);
                    q2a = 3 + rng.nextInt(3); q2b = 3 + rng.nextInt(3);
                    q3a = 3 + rng.nextInt(3); q3b = 4;
                    ia2_1a = 3 + rng.nextInt(3); ia2_1b = 3 + rng.nextInt(3);
                    ia2_2a = 3 + rng.nextInt(3); ia2_2b = 3 + rng.nextInt(3);
                    ia2_3a = 3 + rng.nextInt(3); ia2_3b = 4;
                    cta = 8 + rng.nextInt(2);
                } else if (markRoll < 0.88) {
                    // Average tier: IA1 ~ 12-14, IA2 ~ 12-14, CTA 7-8 (Total CIE ~ 31-36)
                    q1a = 2 + rng.nextInt(3); q1b = 2 + rng.nextInt(3);
                    q2a = 3 + rng.nextInt(2); q2b = 2 + rng.nextInt(3);
                    q3a = 2 + rng.nextInt(3); q3b = 3;
                    ia2_1a = 2 + rng.nextInt(3); ia2_1b = 3 + rng.nextInt(2);
                    ia2_2a = 2 + rng.nextInt(3); ia2_2b = 2 + rng.nextInt(3);
                    ia2_3a = 2 + rng.nextInt(3); ia2_3b = 3;
                    cta = 7 + rng.nextInt(2);
                } else {
                    // Low tier: IA1 ~ 8-11, IA2 ~ 8-11, CTA 6-7 (Total CIE ~ 22-29)
                    q1a = 1 + rng.nextInt(3); q1b = 1 + rng.nextInt(3);
                    q2a = 2 + rng.nextInt(2); q2b = 1 + rng.nextInt(3);
                    q3a = 1 + rng.nextInt(3); q3b = 2;
                    ia2_1a = 2 + rng.nextInt(2); ia2_1b = 1 + rng.nextInt(3);
                    ia2_2a = 1 + rng.nextInt(3); ia2_2b = 2 + rng.nextInt(2);
                    ia2_3a = 1 + rng.nextInt(3); ia2_3b = 2;
                    cta = 6 + rng.nextInt(2);
                }

                q1a = Math.min(5, Math.max(0, q1a));
                q1b = Math.min(5, Math.max(0, q1b));
                q2a = Math.min(5, Math.max(0, q2a));
                q2b = Math.min(5, Math.max(0, q2b));
                q3a = Math.min(5, Math.max(0, q3a));
                q3b = Math.min(5, Math.max(0, q3b));

                ia2_1a = Math.min(5, Math.max(0, ia2_1a));
                ia2_1b = Math.min(5, Math.max(0, ia2_1b));
                ia2_2a = Math.min(5, Math.max(0, ia2_2a));
                ia2_2b = Math.min(5, Math.max(0, ia2_2b));
                ia2_3a = Math.min(5, Math.max(0, ia2_3a));
                ia2_3b = Math.min(5, Math.max(0, ia2_3b));

                int ia1Total = Math.max(q1a + q1b, q2a + q2b) + (q3a + q3b);
                int ia2Total = Math.max(ia2_1a + ia2_1b, ia2_2a + ia2_2b) + (ia2_3a + ia2_3b);
                int best2 = ia1Total + ia2Total;
                int totalCie = best2 + cta;
                boolean isDirectOneCredit = com.sdmcet.ise.service.AttendanceService.getCourseCredits(courseCode) == 1;

                marksList.add(CieMark.builder()
                        .courseCode(courseCode)
                        .courseName(courseName)
                        .studentUsn(usn)
                        .semester(5)
                        .ia1(ia1Total)
                        .ia1Q1a(isDirectOneCredit ? null : q1a).ia1Q1b(isDirectOneCredit ? null : q1b)
                        .ia1Q2a(isDirectOneCredit ? null : q2a).ia1Q2b(isDirectOneCredit ? null : q2b)
                        .ia1Q3a(isDirectOneCredit ? null : q3a).ia1Q3b(isDirectOneCredit ? null : q3b)
                        .ia2(ia2Total)
                        .ia2Q1a(isDirectOneCredit ? null : ia2_1a).ia2Q1b(isDirectOneCredit ? null : ia2_1b)
                        .ia2Q2a(isDirectOneCredit ? null : ia2_2a).ia2Q2b(isDirectOneCredit ? null : ia2_2b)
                        .ia2Q3a(isDirectOneCredit ? null : ia2_3a).ia2Q3b(isDirectOneCredit ? null : ia2_3b)
                        .ia3(null)
                        .bestOfTwoIa(best2)
                        .cta(cta)
                        .totalCie(totalCie)
                        .build());
            }
        }

        java.sql.Timestamp now = java.sql.Timestamp.valueOf(java.time.LocalDateTime.now());
        jdbcTemplate.batchUpdate(
                "INSERT INTO cie_marks " +
                        "(course_code, course_name, student_usn, semester, ia1, " +
                        "ia1_q1a, ia1_q1b, ia1_q2a, ia1_q2b, ia1_q3a, ia1_q3b, " +
                        "ia2, ia2_q1a, ia2_q1b, ia2_q2a, ia2_q2b, ia2_q3a, ia2_q3b, " +
                        "ia3, best_of_two_ia, cta, total_cie, updated_at) " +
                        "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                marksList,
                500,
                (ps, m) -> {
                    ps.setString(1, m.getCourseCode());
                    ps.setString(2, m.getCourseName());
                    ps.setString(3, m.getStudentUsn());
                    ps.setObject(4, m.getSemester(), java.sql.Types.INTEGER);
                    ps.setObject(5, m.getIa1(), java.sql.Types.INTEGER);
                    ps.setObject(6, m.getIa1Q1a(), java.sql.Types.INTEGER);
                    ps.setObject(7, m.getIa1Q1b(), java.sql.Types.INTEGER);
                    ps.setObject(8, m.getIa1Q2a(), java.sql.Types.INTEGER);
                    ps.setObject(9, m.getIa1Q2b(), java.sql.Types.INTEGER);
                    ps.setObject(10, m.getIa1Q3a(), java.sql.Types.INTEGER);
                    ps.setObject(11, m.getIa1Q3b(), java.sql.Types.INTEGER);
                    ps.setObject(12, m.getIa2(), java.sql.Types.INTEGER);
                    ps.setObject(13, m.getIa2Q1a(), java.sql.Types.INTEGER);
                    ps.setObject(14, m.getIa2Q1b(), java.sql.Types.INTEGER);
                    ps.setObject(15, m.getIa2Q2a(), java.sql.Types.INTEGER);
                    ps.setObject(16, m.getIa2Q2b(), java.sql.Types.INTEGER);
                    ps.setObject(17, m.getIa2Q3a(), java.sql.Types.INTEGER);
                    ps.setObject(18, m.getIa2Q3b(), java.sql.Types.INTEGER);
                    ps.setObject(19, m.getIa3(), java.sql.Types.INTEGER);
                    ps.setObject(20, m.getBestOfTwoIa(), java.sql.Types.INTEGER);
                    ps.setObject(21, m.getCta(), java.sql.Types.INTEGER);
                    ps.setObject(22, m.getTotalCie(), java.sql.Types.INTEGER);
                    ps.setTimestamp(23, now);
                }
        );
        log.info("Seeded {} distinct Question-Wise CIE Marks records for SDMCET students.", marksList.size());
    }

    private void clearSubQuestionsForOneCreditCourses() {
        List<CieMark> toUpdate = new ArrayList<>();
        for (CieMark m : cieMarkRepository.findAll()) {
            if (com.sdmcet.ise.service.AttendanceService.getCourseCredits(m.getCourseCode()) == 1) {
                boolean hasAnySub = m.getIa1Q1a() != null || m.getIa1Q1b() != null ||
                        m.getIa1Q2a() != null || m.getIa1Q2b() != null ||
                        m.getIa1Q3a() != null || m.getIa1Q3b() != null ||
                        m.getIa2Q1a() != null || m.getIa2Q1b() != null ||
                        m.getIa2Q2a() != null || m.getIa2Q2b() != null ||
                        m.getIa2Q3a() != null || m.getIa2Q3b() != null ||
                        m.getIa3Q1a() != null || m.getIa3Q1b() != null ||
                        m.getIa3Q2a() != null || m.getIa3Q2b() != null ||
                        m.getIa3Q3a() != null || m.getIa3Q3b() != null;
                if (hasAnySub) {
                    m.setIa1Q1a(null); m.setIa1Q1b(null); m.setIa1Q2a(null); m.setIa1Q2b(null); m.setIa1Q3a(null); m.setIa1Q3b(null);
                    m.setIa2Q1a(null); m.setIa2Q1b(null); m.setIa2Q2a(null); m.setIa2Q2b(null); m.setIa2Q3a(null); m.setIa2Q3b(null);
                    m.setIa3Q1a(null); m.setIa3Q1b(null); m.setIa3Q2a(null); m.setIa3Q2b(null); m.setIa3Q3a(null); m.setIa3Q3b(null);
                    toUpdate.add(m);
                }
            }
        }
        if (!toUpdate.isEmpty()) {
            cieMarkRepository.saveAll(toUpdate);
            log.info("Cleared Q1a..Q3b sub-question split on {} existing 1-credit CIE mark record(s).", toUpdate.size());
        }
    }
}
