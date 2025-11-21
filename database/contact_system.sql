/*
 Navicat Premium Dump SQL

 Source Server         : 本地mysql（3306）
 Source Server Type    : MySQL
 Source Server Version : 80044 (8.0.44)
 Source Host           : localhost:3306
 Source Schema         : contact_system

 Target Server Type    : MySQL
 Target Server Version : 80044 (8.0.44)
 File Encoding         : 65001

 Date: 21/11/2025 11:04:21
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for backup_records
-- ----------------------------
DROP TABLE IF EXISTS `backup_records`;
CREATE TABLE `backup_records` (
  `id` int NOT NULL AUTO_INCREMENT,
  `backup_time` datetime NOT NULL,
  `backup_format` enum('json','sql') COLLATE utf8mb4_unicode_ci NOT NULL,
  `file_size` int DEFAULT NULL,
  `created_by` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `idx_backup_time` (`backup_time`),
  KEY `created_by` (`created_by`),
  CONSTRAINT `backup_records_ibfk_1` FOREIGN KEY (`created_by`) REFERENCES `users` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------
-- Records of backup_records
-- ----------------------------
BEGIN;
COMMIT;

-- ----------------------------
-- Table structure for contact_groups
-- ----------------------------
DROP TABLE IF EXISTS `contact_groups`;
CREATE TABLE `contact_groups` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `name` varchar(50) NOT NULL,
  `description` varchar(255) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `contact_groups_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- ----------------------------
-- Records of contact_groups
-- ----------------------------
BEGIN;
INSERT INTO `contact_groups` (`id`, `user_id`, `name`, `description`, `created_at`) VALUES (1, 2, '亲人', '最亲的人', '2025-11-20 09:30:42');
INSERT INTO `contact_groups` (`id`, `user_id`, `name`, `description`, `created_at`) VALUES (4, 4, '家人', '家庭成员', '2025-11-20 14:02:29');
INSERT INTO `contact_groups` (`id`, `user_id`, `name`, `description`, `created_at`) VALUES (5, 4, '同事', '工作同事', '2025-11-20 14:02:29');
INSERT INTO `contact_groups` (`id`, `user_id`, `name`, `description`, `created_at`) VALUES (6, 4, '朋友', '好朋友们', '2025-11-20 14:02:29');
COMMIT;

-- ----------------------------
-- Table structure for contacts
-- ----------------------------
DROP TABLE IF EXISTS `contacts`;
CREATE TABLE `contacts` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `group_id` int DEFAULT NULL,
  `name` varchar(50) NOT NULL,
  `phone` varchar(20) DEFAULT NULL,
  `email` varchar(100) DEFAULT NULL,
  `address` varchar(255) DEFAULT NULL,
  `region` varchar(50) DEFAULT NULL,
  `birthday` date DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  KEY `group_id` (`group_id`),
  KEY `idx_contacts_name` (`name`),
  KEY `idx_contacts_phone` (`phone`),
  KEY `idx_contacts_region` (`region`),
  KEY `idx_contacts_birthday` (`birthday`),
  CONSTRAINT `contacts_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
  CONSTRAINT `contacts_ibfk_2` FOREIGN KEY (`group_id`) REFERENCES `contact_groups` (`id`) ON DELETE SET NULL
) ENGINE=InnoDB AUTO_INCREMENT=20 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- ----------------------------
-- Records of contacts
-- ----------------------------
BEGIN;
INSERT INTO `contacts` (`id`, `user_id`, `group_id`, `name`, `phone`, `email`, `address`, `region`, `birthday`, `created_at`, `updated_at`) VALUES (1, 2, NULL, '张三', '13800138888', 'zhangsan@example.com', '北京市朝阳区', '北京', NULL, '2025-11-20 09:31:07', '2025-11-20 09:31:57');
INSERT INTO `contacts` (`id`, `user_id`, `group_id`, `name`, `phone`, `email`, `address`, `region`, `birthday`, `created_at`, `updated_at`) VALUES (2, 2, 1, '李四', '13900139000', 'lisi@example.com', '上海市浦东新区', '上海', NULL, '2025-11-20 09:31:15', '2025-11-20 09:31:15');
INSERT INTO `contacts` (`id`, `user_id`, `group_id`, `name`, `phone`, `email`, `address`, `region`, `birthday`, `created_at`, `updated_at`) VALUES (4, 2, 1, '赵六', '13600136000', NULL, NULL, '深圳', '1990-12-25', '2025-11-20 09:36:52', '2025-11-20 09:36:52');
INSERT INTO `contacts` (`id`, `user_id`, `group_id`, `name`, `phone`, `email`, `address`, `region`, `birthday`, `created_at`, `updated_at`) VALUES (7, 2, 1, '钱七', '13500135000', 'qianqi@example.com', '杭州市西湖区', '浙江', '1988-03-15', '2025-11-20 09:37:23', '2025-11-20 09:37:23');
INSERT INTO `contacts` (`id`, `user_id`, `group_id`, `name`, `phone`, `email`, `address`, `region`, `birthday`, `created_at`, `updated_at`) VALUES (8, 2, 1, '孙八', '13400134000', 'sunba@example.com', '成都市武侯区', '四川', '1992-06-20', '2025-11-20 09:37:23', '2025-11-20 09:37:23');
INSERT INTO `contacts` (`id`, `user_id`, `group_id`, `name`, `phone`, `email`, `address`, `region`, `birthday`, `created_at`, `updated_at`) VALUES (9, 2, 1, '周九', '13300133000', 'zhoujiu@example.com', '南京市鼓楼区', '江苏', NULL, '2025-11-20 09:37:23', '2025-11-20 09:37:23');
INSERT INTO `contacts` (`id`, `user_id`, `group_id`, `name`, `phone`, `email`, `address`, `region`, `birthday`, `created_at`, `updated_at`) VALUES (12, 4, 4, '张伟', '13800138001', 'zhangwei@example.com', '北京市朝阳区建国路88号', '北京', '1970-05-15', '2025-11-20 14:02:44', '2025-11-20 14:02:44');
INSERT INTO `contacts` (`id`, `user_id`, `group_id`, `name`, `phone`, `email`, `address`, `region`, `birthday`, `created_at`, `updated_at`) VALUES (13, 4, 4, '李梅', '13800138002', 'limei@example.com', '北京市朝阳区建国路88号', '北京', '1972-08-20', '2025-11-20 14:02:44', '2025-11-20 14:02:44');
INSERT INTO `contacts` (`id`, `user_id`, `group_id`, `name`, `phone`, `email`, `address`, `region`, `birthday`, `created_at`, `updated_at`) VALUES (14, 4, 5, '王强', '13900139001', 'wangqiang@company.com', '上海市浦东新区世纪大道1号', '上海', '1985-03-10', '2025-11-20 14:02:44', '2025-11-20 14:02:44');
INSERT INTO `contacts` (`id`, `user_id`, `group_id`, `name`, `phone`, `email`, `address`, `region`, `birthday`, `created_at`, `updated_at`) VALUES (15, 4, 5, '刘洋', '13900139002', 'liuyang@company.com', '上海市浦东新区陆家嘴环路1000号', '上海', '1990-11-25', '2025-11-20 14:02:44', '2025-11-20 14:02:44');
INSERT INTO `contacts` (`id`, `user_id`, `group_id`, `name`, `phone`, `email`, `address`, `region`, `birthday`, `created_at`, `updated_at`) VALUES (16, 4, 6, '陈晓', '13700137001', 'chenxiao@example.com', '广州市天河区珠江新城花城大道88号', '广州', '1992-06-18', '2025-11-20 14:02:59', '2025-11-20 14:02:59');
INSERT INTO `contacts` (`id`, `user_id`, `group_id`, `name`, `phone`, `email`, `address`, `region`, `birthday`, `created_at`, `updated_at`) VALUES (17, 4, 6, '赵敏', '13700137002', 'zhaomin@example.com', '深圳市南山区科技园南区深南大道', '深圳', '1993-09-05', '2025-11-20 14:02:59', '2025-11-20 14:02:59');
INSERT INTO `contacts` (`id`, `user_id`, `group_id`, `name`, `phone`, `email`, `address`, `region`, `birthday`, `created_at`, `updated_at`) VALUES (18, 4, NULL, '孙悟空', '13600136001', 'sunwukong@example.com', '杭州市西湖区灵隐路1号', '杭州', NULL, '2025-11-20 14:02:59', '2025-11-20 14:02:59');
INSERT INTO `contacts` (`id`, `user_id`, `group_id`, `name`, `phone`, `email`, `address`, `region`, `birthday`, `created_at`, `updated_at`) VALUES (19, 4, NULL, '周杰伦', '13500135001', 'jay@example.com', '台北市信义区信义路五段7号', '台北', '1979-01-18', '2025-11-20 14:02:59', '2025-11-20 14:02:59');
COMMIT;

-- ----------------------------
-- Table structure for operation_logs
-- ----------------------------
DROP TABLE IF EXISTS `operation_logs`;
CREATE TABLE `operation_logs` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int DEFAULT NULL,
  `username` varchar(50) NOT NULL DEFAULT '',
  `operation_type` varchar(100) NOT NULL,
  `details` text,
  `ip_address` varchar(45) DEFAULT NULL,
  `created_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  KEY `idx_operation_type` (`operation_type`),
  KEY `idx_created_at` (`created_at`),
  CONSTRAINT `operation_logs_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE SET NULL
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- ----------------------------
-- Records of operation_logs
-- ----------------------------
BEGIN;
INSERT INTO `operation_logs` (`id`, `user_id`, `username`, `operation_type`, `details`, `ip_address`, `created_at`) VALUES (1, 3, 'azu', 'auth.login', '{\"username\": \"azu\"}', '127.0.0.1', '2025-11-20 18:12:23');
INSERT INTO `operation_logs` (`id`, `user_id`, `username`, `operation_type`, `details`, `ip_address`, `created_at`) VALUES (2, 3, 'azu', 'system.backup', '{\"format\": \"json\", \"file_size\": 0}', '127.0.0.1', '2025-11-20 18:20:26');
INSERT INTO `operation_logs` (`id`, `user_id`, `username`, `operation_type`, `details`, `ip_address`, `created_at`) VALUES (3, 3, 'azu', 'auth.login', '{\"username\": \"azu\"}', '127.0.0.1', '2025-11-21 02:08:33');
INSERT INTO `operation_logs` (`id`, `user_id`, `username`, `operation_type`, `details`, `ip_address`, `created_at`) VALUES (4, 3, 'azu', 'system.backup', '{\"format\": \"json\", \"file_size\": 0}', '127.0.0.1', '2025-11-21 02:08:36');
INSERT INTO `operation_logs` (`id`, `user_id`, `username`, `operation_type`, `details`, `ip_address`, `created_at`) VALUES (5, 3, 'azu', 'system.backup', '{\"format\": \"json\", \"file_size\": 9283}', '127.0.0.1', '2025-11-21 02:12:31');
INSERT INTO `operation_logs` (`id`, `user_id`, `username`, `operation_type`, `details`, `ip_address`, `created_at`) VALUES (6, 4, 'demo', 'auth.login', '{\"username\": \"demo\"}', '127.0.0.1', '2025-11-21 02:57:59');
COMMIT;

-- ----------------------------
-- Table structure for system_settings
-- ----------------------------
DROP TABLE IF EXISTS `system_settings`;
CREATE TABLE `system_settings` (
  `id` int NOT NULL AUTO_INCREMENT,
  `key` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `value` text COLLATE utf8mb4_unicode_ci NOT NULL,
  `description` varchar(255) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `updated_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  `updated_by` int DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `key` (`key`),
  UNIQUE KEY `idx_key` (`key`),
  KEY `updated_by` (`updated_by`),
  CONSTRAINT `system_settings_ibfk_1` FOREIGN KEY (`updated_by`) REFERENCES `users` (`id`) ON DELETE SET NULL
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------
-- Records of system_settings
-- ----------------------------
BEGIN;
INSERT INTO `system_settings` (`id`, `key`, `value`, `description`, `updated_at`, `updated_by`) VALUES (1, 'system_name', '通讯录系统', 'ç³»ç»Ÿæ˜¾ç¤ºåç§°', '2025-11-20 17:35:29', 3);
INSERT INTO `system_settings` (`id`, `key`, `value`, `description`, `updated_at`, `updated_by`) VALUES (2, 'page_size', '20', 'åˆ—è¡¨åˆ†é¡µå¤§å°', '2025-11-20 17:35:29', 3);
COMMIT;

-- ----------------------------
-- Table structure for users
-- ----------------------------
DROP TABLE IF EXISTS `users`;
CREATE TABLE `users` (
  `id` int NOT NULL AUTO_INCREMENT,
  `username` varchar(50) NOT NULL,
  `password_hash` varchar(255) NOT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `role` varchar(20) NOT NULL DEFAULT 'user',
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- ----------------------------
-- Records of users
-- ----------------------------
BEGIN;
INSERT INTO `users` (`id`, `username`, `password_hash`, `created_at`, `role`) VALUES (1, 'testuser', 'scrypt:32768:8:1$oJh3K8oodurfcaVN$b5e04e2558fdc1f23e310a611a475eb7fdf2d177b2c87ca0e3a1de96863a5252279a627e6c1bdbc6af436b79a8164db0e71f3644516f6fab83fd633bda2d950f', '2025-11-20 05:04:38', 'admin');
INSERT INTO `users` (`id`, `username`, `password_hash`, `created_at`, `role`) VALUES (2, 'demouser', 'scrypt:32768:8:1$Ij77hffJckvM2J9I$062d176f894fc9e086cb2e5e5ac82ab0f6a93b7e6daf465cc9100c62a36de4af3505199880639ba952e8775e5024d55479d6542defad2b2d54c31416c5f57058', '2025-11-20 09:29:34', 'user');
INSERT INTO `users` (`id`, `username`, `password_hash`, `created_at`, `role`) VALUES (3, 'azu', 'scrypt:32768:8:1$KAeO99qvduEgqQZS$0e56e75abd0d0b0ec6a660352694d0967b593c6c49aa79b3e2aa511f6606e4ac5a536d5e4a46ba74169e1cb12712fe2139f6a79d1b9b8ba69d50b513ed5d749c', '2025-11-20 11:07:39', 'admin');
INSERT INTO `users` (`id`, `username`, `password_hash`, `created_at`, `role`) VALUES (4, 'demo', 'scrypt:32768:8:1$MrhGoJRaVCUPGSrj$368d931f26a0cd871dcae325d7d8b72bcc1be96fbb5912fd73c966fa2da1375a7a53d9a90524d8cd3e6f97782f6c30a8b7d858545e8e125f07dac204704a7ade', '2025-11-20 14:02:00', 'user');
INSERT INTO `users` (`id`, `username`, `password_hash`, `created_at`, `role`) VALUES (5, 'user2', 'scrypt:32768:8:1$jEOGehbZgPamzomy$10949a2fff1124bdb92ae987bb5d434e3863cdbfc1183c0613c67fc4a2b8220a40b9f0f86622528c80bc393f06a4dc751ef7077923bb3a8b2c7697b68e8d854e', '2025-11-20 14:11:28', 'user');
COMMIT;

SET FOREIGN_KEY_CHECKS = 1;
