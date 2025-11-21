<template>
  <Layout>
    <div class="page-container">
      <div class="page-header">
        <h2 class="page-title">数据统计</h2>
        <span class="page-subtitle">查看您的通讯录数据概览</span>
      </div>

      <Loading v-if="loading" tip="加载统计数据中..." />

      <div v-else class="stats-grid">
        <!-- 总体统计卡片 -->
        <div class="stats-row">
          <div class="glass-panel stat-card total">
            <div class="stat-icon-wrapper green">
              <TeamOutlined />
            </div>
            <div class="stat-content">
              <span class="stat-label">联系人总数</span>
              <span class="stat-value">{{ stats.total_contacts || 0 }}</span>
            </div>
          </div>

          <div class="glass-panel stat-card total">
            <div class="stat-icon-wrapper blue">
              <FolderOutlined />
            </div>
            <div class="stat-content">
              <span class="stat-label">分组数量</span>
              <span class="stat-value">{{ stats.total_groups || 0 }}</span>
            </div>
          </div>

          <div class="glass-panel stat-card total">
            <div class="stat-icon-wrapper red">
              <PlusOutlined />
            </div>
            <div class="stat-content">
              <span class="stat-label">本月新增</span>
              <span class="stat-value">{{ stats.contacts_this_month || 0 }}</span>
            </div>
          </div>

          <div class="glass-panel stat-card total">
            <div class="stat-icon-wrapper orange">
              <RiseOutlined />
            </div>
            <div class="stat-content">
              <span class="stat-label">本周新增</span>
              <span class="stat-value">{{ stats.contacts_this_week || 0 }}</span>
            </div>
          </div>
        </div>

        <!-- 分组分布 -->
        <div class="glass-panel section-panel">
          <div class="panel-header">
            <h3 class="panel-title">分组分布</h3>
          </div>
          
          <div class="panel-body">
            <a-empty
              v-if="!stats.by_group || stats.by_group.length === 0"
              description="暂无分组数据"
            />
            <div v-else class="group-stats-grid">
              <div 
                v-for="item in stats.by_group" 
                :key="item.group_name"
                class="group-stat-item"
              >
                <div class="group-icon-small">
                  <FolderOutlined />
                </div>
                <div class="group-info">
                  <span class="group-name">{{ item.group_name || '未分组' }}</span>
                  <span class="group-count">{{ item.count }} 人</span>
                </div>
                <div class="group-bar-bg">
                  <div 
                    class="group-bar-fill" 
                    :style="{ width: Math.min((item.count / stats.total_contacts) * 100, 100) + '%' }"
                  ></div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- 生日提醒 -->
        <div class="glass-panel section-panel">
          <div class="panel-header">
            <h3 class="panel-title">近期生日提醒 (未来30天)</h3>
          </div>
          
          <div class="panel-body">
            <a-empty
              v-if="!birthdays || birthdays.length === 0"
              description="近期没有联系人过生日"
            />
            <div v-else class="birthday-list">
              <div 
                v-for="item in birthdays" 
                :key="item.id"
                class="birthday-item"
              >
                <div class="birthday-icon-wrapper">
                  <GiftOutlined />
                </div>
                <div class="birthday-info">
                  <div class="birthday-name">{{ item.name }}</div>
                  <div class="birthday-date">{{ item.birthday }}</div>
                </div>
                <div class="birthday-tag-wrapper">
                  <a-tag :color="item.days_until === 0 ? 'error' : 'warning'">
                    {{ item.days_until === 0 ? '今天' : `${item.days_until}天后` }}
                  </a-tag>
                  <span class="birthday-age">{{ item.age }}岁</span>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- 地区分布 -->
        <div class="glass-panel section-panel">
          <div class="panel-header">
            <h3 class="panel-title">地区分布</h3>
          </div>
          
          <div class="panel-body">
            <a-empty
              v-if="!stats.by_region || stats.by_region.length === 0"
              description="暂无地区数据"
            />
            <a-table
              v-else
              :columns="regionColumns"
              :data-source="stats.by_region"
              :pagination="false"
              class="custom-table"
            >
              <template #bodyCell="{ column, record }">
                <template v-if="column.key === 'region'">
                  <a-tag color="processing" class="region-tag">
                    {{ record.region || '未知' }}
                  </a-tag>
                </template>
                <template v-else-if="column.key === 'count'">
                  <div class="progress-cell">
                    <span class="progress-text">{{ record.count }} 人</span>
                    <a-progress
                      :percent="Math.round((record.count / stats.total_contacts) * 100)"
                      :show-info="false"
                      stroke-color="#4f46e5"
                      trail-color="#e5e7eb"
                      size="small"
                    />
                  </div>
                </template>
              </template>
            </a-table>
          </div>
        </div>
      </div>
    </div>
  </Layout>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { message } from 'ant-design-vue';
import {
  TeamOutlined,
  FolderOutlined,
  PlusOutlined,
  RiseOutlined,
  GiftOutlined,
} from '@ant-design/icons-vue';
import Layout from '../components/Layout.vue';
import Loading from '../components/Loading.vue';
import statsService from '../services/statsService';

const loading = ref(true);
const stats = ref({});
const birthdays = ref([]);

const regionColumns = [
  {
    title: '地区',
    dataIndex: 'region',
    key: 'region',
    width: '30%',
  },
  {
    title: '联系人数量',
    dataIndex: 'count',
    key: 'count',
  },
];

const loadStats = async () => {
  loading.value = true;
  try {
    const [statsData, birthdaysData] = await Promise.all([
      statsService.getStats(),
      statsService.getBirthdays()
    ]);
    stats.value = statsData;
    birthdays.value = birthdaysData;
  } catch (error) {
    message.error(error.msg || '加载统计数据失败');
  } finally {
    loading.value = false;
  }
};

onMounted(() => {
  loadStats();
});
</script>

<style scoped>
.page-container {
  padding-top: 20px;
}

.page-header {
  margin-bottom: 24px;
}

.page-title {
  font-size: 24px;
  font-weight: 700;
  color: #1f2937;
  margin: 0;
}

.page-subtitle {
  color: #6b7280;
  font-size: 14px;
}

.stats-grid {
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.stats-row {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
  gap: 20px;
}

.stat-card {
  padding: 24px;
  display: flex;
  align-items: center;
  gap: 20px;
  transition: transform 0.3s ease;
}

.stat-card:hover {
  transform: translateY(-4px);
}

.stat-icon-wrapper {
  width: 56px;
  height: 56px;
  border-radius: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24px;
}

.stat-icon-wrapper.green {
  background: rgba(16, 185, 129, 0.1);
  color: #10b981;
}

.stat-icon-wrapper.blue {
  background: rgba(59, 130, 246, 0.1);
  color: #3b82f6;
}

.stat-icon-wrapper.red {
  background: rgba(239, 68, 68, 0.1);
  color: #ef4444;
}

.stat-icon-wrapper.orange {
  background: rgba(245, 158, 11, 0.1);
  color: #f59e0b;
}

.stat-content {
  display: flex;
  flex-direction: column;
}

.stat-label {
  color: #6b7280;
  font-size: 14px;
  margin-bottom: 4px;
}

.stat-value {
  color: #1f2937;
  font-size: 28px;
  font-weight: 700;
  line-height: 1.2;
}

.section-panel {
  padding: 24px;
}

.panel-header {
  margin-bottom: 20px;
  border-bottom: 1px solid rgba(0, 0, 0, 0.05);
  padding-bottom: 12px;
}

.panel-title {
  font-size: 18px;
  font-weight: 600;
  color: #374151;
  margin: 0;
}

.group-stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
  gap: 20px;
}

.group-stat-item {
  background: rgba(255, 255, 255, 0.5);
  border-radius: 12px;
  padding: 16px;
  border: 1px solid rgba(0, 0, 0, 0.03);
}

.group-icon-small {
  width: 32px;
  height: 32px;
  background: rgba(79, 70, 229, 0.1);
  color: #4f46e5;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 12px;
}

.group-info {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
}

.group-name {
  font-weight: 500;
  color: #374151;
}

.group-count {
  font-size: 12px;
  color: #6b7280;
}

.group-bar-bg {
  height: 6px;
  background: #e5e7eb;
  border-radius: 3px;
  overflow: hidden;
}

.group-bar-fill {
  height: 100%;
  background: #4f46e5;
  border-radius: 3px;
}

/* Table Styles */
.custom-table :deep(.ant-table) {
  background: transparent;
}

.custom-table :deep(.ant-table-thead > tr > th) {
  background: rgba(249, 250, 251, 0.5);
  font-weight: 600;
}

.region-tag {
  border: none;
  background: rgba(79, 70, 229, 0.1);
  color: #4f46e5;
}

.progress-cell {
  display: flex;
  align-items: center;
  gap: 12px;
}

.progress-text {
  min-width: 40px;
  text-align: right;
  font-variant-numeric: tabular-nums;
}

/* Birthday Styles */
.birthday-list {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(240px, 1fr));
  gap: 16px;
}

.birthday-item {
  display: flex;
  align-items: center;
  padding: 16px;
  background: rgba(255, 255, 255, 0.5);
  border-radius: 12px;
  border: 1px solid rgba(0, 0, 0, 0.03);
  transition: all 0.3s ease;
}

.birthday-item:hover {
  background: rgba(255, 255, 255, 0.8);
  transform: translateY(-2px);
}

.birthday-icon-wrapper {
  width: 40px;
  height: 40px;
  background: rgba(236, 72, 153, 0.1);
  color: #ec4899;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 18px;
  margin-right: 12px;
}

.birthday-info {
  flex: 1;
}

.birthday-name {
  font-weight: 600;
  color: #1f2937;
  font-size: 14px;
}

.birthday-date {
  color: #6b7280;
  font-size: 12px;
}

.birthday-tag-wrapper {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 4px;
}

.birthday-age {
  font-size: 12px;
  color: #9ca3af;
}
</style>
