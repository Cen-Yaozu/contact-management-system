-- ==========================================
-- 数据库功能验证查询 (SQL Queries for Requirements)
-- ==========================================

-- 1. 快速搜索 (Fast Search)
-- 按姓名或电话查找
SELECT * FROM contacts 
WHERE user_id = 1 
AND (name LIKE '%张%' OR phone LIKE '%138%');

-- 2. 高级搜索 (Advanced Search)
-- 组合条件：分组 + 地区
SELECT c.*, g.name as group_name 
FROM contacts c
LEFT JOIN contact_groups g ON c.group_id = g.id
WHERE c.user_id = 1
AND g.name = '同事'
AND c.region = '北京';

-- 3. 联系人统计 (Contact Statistics)
-- 统计每个分组的人数
SELECT g.name, COUNT(c.id) as count
FROM contact_groups g
LEFT JOIN contacts c ON g.id = c.group_id
WHERE g.user_id = 1
GROUP BY g.id, g.name;

-- 4. 地区分布 (Region Distribution)
-- 统计联系人地区分布
SELECT region, COUNT(*) as count
FROM contacts
WHERE user_id = 1
GROUP BY region
ORDER BY count DESC;

-- 5. 生日提醒 (Birthday Reminder)
-- 查找本月过生日的联系人 (SQLite语法)
SELECT * FROM contacts
WHERE user_id = 1
AND strftime('%m', birthday) = strftime('%m', 'now');

-- 6. 数据备份 (Data Backup - Simulation)
-- 导出所有数据 (通常在应用层做，但SQL可以查出所有)
SELECT * FROM contacts WHERE user_id = 1;
