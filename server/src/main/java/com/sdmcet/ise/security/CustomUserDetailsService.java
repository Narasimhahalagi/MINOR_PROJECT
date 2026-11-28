package com.sdmcet.ise.security;

import com.sdmcet.ise.model.FacultyProfile;
import com.sdmcet.ise.model.User;
import com.sdmcet.ise.repository.FacultyProfileRepository;
import com.sdmcet.ise.repository.UserRepository;
import lombok.RequiredArgsConstructor;
import org.springframework.security.core.userdetails.UserDetails;
import org.springframework.security.core.userdetails.UserDetailsService;
import org.springframework.security.core.userdetails.UsernameNotFoundException;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.Optional;

@Service
@RequiredArgsConstructor
public class CustomUserDetailsService implements UserDetailsService {

    private final UserRepository userRepository;
    private final FacultyProfileRepository facultyProfileRepository;

    @Override
    @Transactional(readOnly = true)
    public UserDetails loadUserByUsername(String username) throws UsernameNotFoundException {
        if (username == null || username.trim().isEmpty()) {
            throw new UsernameNotFoundException("Username cannot be empty");
        }

        String trimmed = username.trim();

        // 1. Strict case-insensitive database lookup directly against the users table
        Optional<User> userOpt = userRepository.findByUsernameIgnoreCase(trimmed);

        // 2. Allow 'isedept01' as legacy alias specifically for HOD 'jdp'
        if (userOpt.isEmpty() && "isedept01".equalsIgnoreCase(trimmed)) {
            userOpt = userRepository.findByUsernameIgnoreCase("jdp");
        }

        // 3. Fallback lookup by faculty employeeId (case-insensitive)
        if (userOpt.isEmpty()) {
            userOpt = facultyProfileRepository.findByEmployeeIdIgnoreCase(trimmed)
                    .map(FacultyProfile::getUser);
        }

        // 4. Reject any unknown username/USN immediately
        User user = userOpt.orElseThrow(() -> 
                new UsernameNotFoundException("Invalid User ID or Password: User not found: " + trimmed));

        return UserPrincipal.create(user);
    }

    @Transactional(readOnly = true)
    public UserDetails loadUserById(Long id) {
        User user = userRepository.findById(id)
                .orElseThrow(() -> new UsernameNotFoundException("User not found with id: " + id));

        return UserPrincipal.create(user);
    }
}
