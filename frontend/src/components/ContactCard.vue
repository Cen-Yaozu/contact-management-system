<template>
  <div class="contact-card-wrapper">
    <a-card :bordered="false" class="contact-card" hoverable>
      <div class="card-header">
        <div class="avatar-section">
          <a-avatar :size="54" class="contact-avatar">
            {{ contact.name.charAt(0).toUpperCase() }}
          </a-avatar>
          <div class="header-info">
            <h3 class="contact-name" :title="contact.name">{{ contact.name }}</h3>
            <div class="meta-row">
              <a-tag v-if="groupName" color="processing" class="group-tag">
                {{ groupName }}
              </a-tag>
              <span class="contact-role">{{ contact.title || '联系人' }}</span>
            </div>
          </div>
        </div>
        
        <div class="card-actions">
          <a-tooltip title="编辑">
            <a-button type="text" shape="circle" @click.stop="$emit('edit', contact)">
              <template #icon><EditOutlined class="action-icon edit" /></template>
            </a-button>
          </a-tooltip>
          <a-tooltip title="删除">
            <a-button type="text" shape="circle" @click.stop="$emit('delete', contact)">
              <template #icon><DeleteOutlined class="action-icon delete" /></template>
            </a-button>
          </a-tooltip>
        </div>
      </div>

      <div class="card-body">
        <div class="info-item" v-if="contact.phone">
          <div class="icon-box phone">
            <PhoneOutlined />
          </div>
          <span class="info-text">{{ contact.phone }}</span>
        </div>
        
        <div class="info-item" v-if="contact.email">
          <div class="icon-box email">
            <MailOutlined />
          </div>
          <span class="info-text" :title="contact.email">{{ contact.email }}</span>
        </div>
        
        <div class="info-item" v-if="contact.address">
          <div class="icon-box address">
            <EnvironmentOutlined />
          </div>
          <span class="info-text" :title="contact.address">{{ contact.address }}</span>
        </div>

        <div class="info-item" v-if="contact.birthday">
          <div class="icon-box birthday">
            <CalendarOutlined />
          </div>
          <span class="info-text">{{ contact.birthday }}</span>
        </div>
      </div>
    </a-card>
  </div>
</template>

<script setup>
import {
  PhoneOutlined,
  MailOutlined,
  EnvironmentOutlined,
  CalendarOutlined,
  EditOutlined,
  DeleteOutlined,
} from '@ant-design/icons-vue';

defineProps({
  contact: {
    type: Object,
    required: true,
  },
  groupName: {
    type: String,
    default: '',
  },
});

defineEmits(['edit', 'delete']);
</script>

<style scoped>
.contact-card-wrapper {
  height: 100%;
}

.contact-card {
  height: 100%;
  background: rgba(255, 255, 255, 0.7);
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.6);
  border-radius: 16px;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.contact-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 12px 24px -8px rgba(0, 0, 0, 0.1);
  background: rgba(255, 255, 255, 0.9);
  border-color: rgba(255, 255, 255, 0.9);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 20px;
  gap: 12px; /* Add gap between avatar/info and actions */
}

.avatar-section {
  display: flex;
  gap: 12px;
  flex: 1; /* Allow this section to take available space */
  min-width: 0; /* Critical for text truncation to work in flex children */
}

.contact-avatar {
  background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
  font-size: 20px;
  font-weight: 600;
  box-shadow: 0 4px 12px rgba(99, 102, 241, 0.3);
  flex-shrink: 0; /* Prevent avatar from shrinking */
}

.header-info {
  display: flex;
  flex-direction: column;
  justify-content: center;
  flex: 1;
  min-width: 0; /* Critical for text truncation */
  gap: 4px;
}

.contact-name {
  margin: 0;
  font-size: 16px;
  font-weight: 600;
  color: #1f2937;
  white-space: nowrap; /* Prevent text wrapping */
  overflow: hidden;
  text-overflow: ellipsis;
  width: 100%;
}

.meta-row {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: nowrap;
  min-width: 0;
}

.group-tag {
  margin: 0;
  border: none;
  background: rgba(99, 102, 241, 0.1);
  color: #6366f1;
  font-size: 10px;
  border-radius: 6px;
  padding: 0 6px;
  flex-shrink: 0; /* Prevent tag from shrinking */
}

.contact-role {
  font-size: 12px;
  color: #6b7280;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.card-actions {
  display: flex;
  gap: 4px;
  /* Removed opacity: 0 to make icons always visible but subtle */
  opacity: 0.6; 
  transition: all 0.3s ease;
  flex-shrink: 0;
}

.contact-card:hover .card-actions {
  opacity: 1;
}

.action-icon {
  font-size: 16px;
  color: #6b7280; /* Darker grey for better visibility */
  transition: color 0.2s;
}

.action-icon.edit:hover {
  color: #4f46e5;
}

.action-icon.delete:hover {
  color: #ef4444;
}

.card-body {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.info-item {
  display: flex;
  align-items: center;
  gap: 12px;
}

.icon-box {
  width: 32px;
  height: 32px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 14px;
  flex-shrink: 0;
}

.icon-box.phone {
  background: rgba(16, 185, 129, 0.1);
  color: #10b981;
}

.icon-box.email {
  background: rgba(59, 130, 246, 0.1);
  color: #3b82f6;
}

.icon-box.address {
  background: rgba(245, 158, 11, 0.1);
  color: #f59e0b;
}

.icon-box.birthday {
  background: rgba(236, 72, 153, 0.1);
  color: #ec4899;
}

.info-text {
  font-size: 13px;
  color: #4b5563;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
</style>
