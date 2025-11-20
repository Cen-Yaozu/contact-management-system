-- Users table for authentication (系统用户表)
CREATE TABLE IF NOT EXISTS users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Contact Groups (分组表: 如家人、朋友、同事)
CREATE TABLE IF NOT EXISTS contact_groups (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    name VARCHAR(50) NOT NULL,
    description VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
);

-- Contacts table (联系人表: 核心数据)
CREATE TABLE IF NOT EXISTS contacts (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    group_id INT,
    name VARCHAR(50) NOT NULL,
    phone VARCHAR(20),
    email VARCHAR(100),
    address VARCHAR(255),
    region VARCHAR(50), -- Added for 'Region Distribution' stats (地区分布统计)
    birthday DATE, -- Used for 'Birthday Reminder' (生日提醒)
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE,
    FOREIGN KEY (group_id) REFERENCES contact_groups (id) ON DELETE SET NULL
);

-- Operation Logs (操作日志表: 系统管理)
CREATE TABLE IF NOT EXISTS operation_logs (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT,
    operation_type VARCHAR(50) NOT NULL, -- e.g., 'ADD', 'UPDATE', 'DELETE', 'LOGIN'
    details TEXT,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE SET NULL
);

-- Indexes for Performance (性能优化: 针对搜索和统计)
-- Index for fast search by name and phone (快速搜索)
CREATE INDEX idx_contacts_name ON contacts(name);
CREATE INDEX idx_contacts_phone ON contacts(phone);
-- Index for region statistics (地区统计)
CREATE INDEX idx_contacts_region ON contacts(region);
-- Index for birthday reminders (生日提醒)
CREATE INDEX idx_contacts_birthday ON contacts(birthday);

