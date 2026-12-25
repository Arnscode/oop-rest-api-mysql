USE auth_db;

-- 1. Tabel Roles
CREATE TABLE IF NOT EXISTS `roles` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `code` VARCHAR(20) NOT NULL UNIQUE COMMENT 'Kode role: FUN, PRO, FIN, ADMIN',
    `name` VARCHAR(50) NOT NULL COMMENT 'Nama role/deskripsi',
    `created_at` DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 2. Tabel Users
CREATE TABLE IF NOT EXISTS `users` (
    `id` INT NOT NULL AUTO_INCREMENT UNIQUE COMMENT 'Auto-increment internal sequence ID',
    `kode_user` VARCHAR(28) NOT NULL PRIMARY KEY COMMENT 'Custom Primary Key User, misal: USR-20260001',
    `username` VARCHAR(50) NOT NULL UNIQUE,
    `email` VARCHAR(100) NOT NULL UNIQUE,
    `password_hash` VARCHAR(255) NOT NULL COMMENT 'Bcrypt Hash',
    `full_name` VARCHAR(100) NOT NULL,
    `role_id` INT NOT NULL,
    `is_active` TINYINT(1) NOT NULL DEFAULT 1 COMMENT '1 = Active, 0 = Disabled',
    `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    `updated_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT `fk_users_roles` FOREIGN KEY (`role_id`) REFERENCES `roles` (`id`) ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 3. Tabel User Event Audit Logs
CREATE TABLE IF NOT EXISTS `user_audit_logs` (
    `id` BIGINT AUTO_INCREMENT PRIMARY KEY,
    `user_id` INT NULL,
    `event_type` VARCHAR(50) NOT NULL COMMENT 'LOGIN_SUCCESS, USER_CREATED, ROLE_UPDATED',
    `ip_address` VARCHAR(45) NULL,
    `user_agent` VARCHAR(255) NULL,
    `redpanda_published` TINYINT(1) DEFAULT 0,
    `created_at` DATETIME DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT `fk_audit_users` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Seeding Initial Data Roles
INSERT INTO `roles` (`code`, `name`) VALUES
('ADMIN', 'System Administrator'),
('FUN', 'Fundraising Officer'),
('PRO', 'Distribution / Program Officer'),
('FIN', 'Finance & Accounting Officer')
ON DUPLICATE KEY UPDATE `name` = VALUES(`name`);   