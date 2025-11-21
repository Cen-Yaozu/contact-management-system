<template>
  <Layout>
    <div class="address-book-container">
      <!-- 左侧分组侧边栏 -->
      <div class="group-sidebar glass-panel">
        <div class="sidebar-header">
          <h3 class="sidebar-title">分组</h3>
          <a-tooltip title="新建分组">
            <a-button type="text" shape="circle" size="small" @click="showGroupModal(null)">
              <template #icon><PlusOutlined /></template>
            </a-button>
          </a-tooltip>
        </div>

        <div class="group-list">
          <div
            class="group-item"
            :class="{ active: !selectedGroupId }"
            @click="handleGroupSelect(null)"
          >
            <div class="group-icon"><TeamOutlined /></div>
            <span class="group-name">全部联系人</span>
            <span class="group-count">{{ totalContacts }}</span>
          </div>

          <div
            v-for="group in groups"
            :key="group.id"
            class="group-item"
            :class="{ active: selectedGroupId === group.id }"
            @click="handleGroupSelect(group.id)"
          >
            <div class="group-icon"><FolderOutlined /></div>
            <span class="group-name">{{ group.name }}</span>
            
            <!-- 分组操作按钮 (悬停显示) -->
            <div class="group-actions" v-if="selectedGroupId === group.id || hoverGroupId === group.id">
              <EditOutlined class="action-icon" @click.stop="showGroupModal(group)" />
              <DeleteOutlined class="action-icon delete" @click.stop="handleDeleteGroup(group)" />
            </div>
            <span v-else class="group-count">{{ group.contact_count }}</span>
          </div>
        </div>
      </div>

      <!-- 右侧联系人列表 -->
      <div class="contacts-main glass-panel">
        <div class="main-header">
          <div class="header-left">
            <h2 class="current-group-title">
              {{ currentGroupName }}
            </h2>
            <span class="contact-count-badge">{{ currentGroupCount }} 位联系人</span>
          </div>
          
          <div class="toolbar-right">
            <a-space>
              <a-input-search
                v-model:value="searchQuery"
                placeholder="搜索联系人（姓名、电话、邮箱）"
                style="width: 280px"
                @search="handleSearch"
                allow-clear
              />
              <a-button 
                :type="showAdvancedSearch ? 'primary' : 'default'"
                @click="toggleAdvancedSearch"
              >
                <template #icon><FilterOutlined /></template>
                高级搜索
              </a-button>
              
              <a-tooltip title="近期生日">
                <a-badge :count="upcomingBirthdays.length" :offset="[-5, 5]">
                  <a-button @click="showBirthdayModal">
                    <template #icon><GiftOutlined /></template>
                  </a-button>
                </a-badge>
              </a-tooltip>

              <ImportExportToolbar @import-success="loadContacts" />
              <a-button type="primary" @click="showAddModal">
                <template #icon><PlusOutlined /></template>
                新建
              </a-button>
            </a-space>
          </div>
        </div>

        <!-- 高级搜索面板 -->
        <div v-if="showAdvancedSearch" class="advanced-search-panel glass-panel" style="margin-top: 16px; padding: 20px;">
          <a-form layout="inline" :model="advancedSearchForm">
            <a-form-item label="姓名">
              <a-input v-model:value="advancedSearchForm.name" placeholder="输入姓名" allow-clear />
            </a-form-item>
            <a-form-item label="电话">
              <a-input v-model:value="advancedSearchForm.phone" placeholder="输入电话" allow-clear />
            </a-form-item>
            <a-form-item label="地区">
              <a-input v-model:value="advancedSearchForm.region" placeholder="输入地区" allow-clear />
            </a-form-item>
            <a-form-item>
              <a-space>
                <a-button type="primary" @click="handleAdvancedSearch">搜索</a-button>
                <a-button @click="resetAdvancedSearch">重置</a-button>
              </a-space>
            </a-form-item>
          </a-form>
        </div>

        <!-- 生日提醒弹窗 -->
        <a-modal
          v-model:open="birthdayModalVisible"
          title="近期生日提醒 (未来30天)"
          :footer="null"
          width="500px"
        >
          <a-empty
            v-if="!upcomingBirthdays || upcomingBirthdays.length === 0"
            description="近期没有联系人过生日"
          />
          <a-list
            v-else
            item-layout="horizontal"
            :data-source="upcomingBirthdays"
          >
            <template #renderItem="{ item }">
              <a-list-item>
                <a-list-item-meta
                  :description="`${item.birthday} (${item.age}岁)`"
                >
                  <template #title>
                    <span style="font-weight: 600">{{ item.name }}</span>
                  </template>
                  <template #avatar>
                    <a-avatar style="background-color: #ec4899">
                      <template #icon><GiftOutlined /></template>
                    </a-avatar>
                  </template>
                </a-list-item-meta>
                <a-tag :color="item.days_until === 0 ? 'error' : 'warning'">
                  {{ item.days_until === 0 ? '今天' : `${item.days_until}天后` }}
                </a-tag>
              </a-list-item>
            </template>
          </a-list>
        </a-modal>
        <div class="contacts-content">
          <Loading v-if="loading" tip="加载联系人中..." />

          <div v-else-if="contacts.length === 0" class="empty-state">
            <a-empty
              image="https://gw.alipayobjects.com/zos/antfincdn/ZHrcdLPrvN/empty.svg"
              :image-style="{ height: '120px' }"
              description="暂无联系人"
            >
              <a-button type="primary" @click="showAddModal">
                添加联系人
              </a-button>
            </a-empty>
          </div>

          <div v-else class="contacts-grid-wrapper">
            <a-row :gutter="[20, 20]">
              <a-col
                v-for="contact in contacts"
                :key="contact.id"
                :xs="24"
                :sm="12"
                :lg="8"
                :xl="8"
                :xxl="6"
              >
                <ContactCard
                  :contact="contact"
                  :group-name="getGroupName(contact.group_id)"
                  @edit="showEditModal"
                  @delete="handleDelete"
                />
              </a-col>
            </a-row>
          </div>
        </div>
      </div>

      <!-- 弹窗组件 -->
      <ContactModal
        v-model:open="modalVisible"
        :contact="currentContact"
        :groups="groups"
        @success="handleContactSuccess"
      />

      <GroupModal
        v-model:open="groupModalVisible"
        :group="currentGroup"
        @success="handleGroupSuccess"
      />
    </div>
  </Layout>
</template>

<script setup>
import { ref, computed, onMounted, reactive } from 'vue';
import { message, Modal } from 'ant-design-vue';
import { 
  PlusOutlined, 
  TeamOutlined, 
  FolderOutlined,
  UserAddOutlined,
  EditOutlined,
  DeleteOutlined,
  FilterOutlined,
  GiftOutlined
} from '@ant-design/icons-vue';
import Layout from '../components/Layout.vue';
import Loading from '../components/Loading.vue';
import ContactCard from '../components/ContactCard.vue';
import ContactModal from '../components/ContactModal.vue';
import GroupModal from '../components/GroupModal.vue';
import ImportExportToolbar from '../components/ImportExportToolbar.vue';
import contactService from '../services/contactService';
import groupService from '../services/groupService';
import statsService from '../services/statsService';

const loading = ref(true);
const contacts = ref([]);
const groups = ref([]);
const modalVisible = ref(false);
const groupModalVisible = ref(false);
const currentContact = ref(null);
const currentGroup = ref(null);
const searchQuery = ref('');
const selectedGroupId = ref(null);
const hoverGroupId = ref(null);

// Birthday State
const upcomingBirthdays = ref([]);
const birthdayModalVisible = ref(false);

// Advanced Search State
const showAdvancedSearch = ref(false);
const advancedSearchForm = reactive({
  name: '',
  phone: '',
  region: '',
});

// Computed
const totalContacts = computed(() => {
  return groups.value.reduce((sum, group) => sum + (group.contact_count || 0), 0);
});

const currentGroupCount = computed(() => {
  if (!selectedGroupId.value) return contacts.value.length;
  const group = groups.value.find(g => g.id === selectedGroupId.value);
  return group ? group.contact_count : contacts.value.length;
});

const currentGroupName = computed(() => {
  return getGroupName(selectedGroupId.value);
});

const filteredContacts = computed(() => {
  // Filtering is now handled by the backend, so we just return the contacts
  return contacts.value;
});

const toggleAdvancedSearch = () => {
  showAdvancedSearch.value = !showAdvancedSearch.value;
};

const handleAdvancedSearch = () => {
  loadContacts();
};

const resetAdvancedSearch = () => {
  advancedSearchForm.name = '';
  advancedSearchForm.phone = '';
  advancedSearchForm.region = '';
  loadContacts();
};

const showBirthdayModal = () => {
  birthdayModalVisible.value = true;
};

// Helper functions
const getGroupName = (groupId) => {
  if (!groupId) return '全部联系人';
  const group = groups.value.find(g => g.id === groupId);
  return group ? group.name : '全部联系人';
};

const getGroupNameForContact = (groupId) => {
  if (!groupId) return null;
  const group = groups.value.find(g => g.id === groupId);
  return group ? group.name : '未知分组';
};

// 数据加载
const loadContacts = async () => {
  loading.value = true;
  try {
    const params = {};
    
    // Basic Search
    if (searchQuery.value) {
      params.q = searchQuery.value;
    }
    
    // Group Filter
    if (selectedGroupId.value) {
      params.group_id = selectedGroupId.value;
    }
    
    // Advanced Search
    if (showAdvancedSearch.value) {
      if (advancedSearchForm.name) params.name = advancedSearchForm.name;
      if (advancedSearchForm.phone) params.phone = advancedSearchForm.phone;
      if (advancedSearchForm.region) params.region = advancedSearchForm.region;
    }

    const [contactsData, groupsData, birthdaysData] = await Promise.all([
      contactService.getContacts(params),
      groupService.getGroups(),
      statsService.getBirthdays()
    ]);

    contacts.value = contactsData || [];
    groups.value = groupsData || [];
    upcomingBirthdays.value = birthdaysData || [];
  } catch (error) {
    message.error(error.msg || '加载数据失败');
  } finally {
    loading.value = false;
  }
};

const loadGroups = async () => {
  try {
    groups.value = await groupService.getGroups();
  } catch (error) {
    console.error('加载分组失败:', error);
  }
};

// 事件处理
const handleGroupSelect = (groupId) => {
  selectedGroupId.value = groupId;
  loadContacts();
};

const showAddModal = () => {
  currentContact.value = null;
  // 如果当前选中了分组，自动填入分组ID
  if (selectedGroupId.value) {
    currentContact.value = { group_id: selectedGroupId.value };
  }
  modalVisible.value = true;
};

const showEditModal = (contact) => {
  currentContact.value = contact;
  modalVisible.value = true;
};

const showGroupModal = (group = null) => {
  currentGroup.value = group;
  groupModalVisible.value = true;
};

const handleContactSuccess = () => {
  loadContacts();
  loadGroups(); // 刷新分组计数
};

const handleGroupSuccess = () => {
  loadGroups();
};

const handleDelete = (contact) => {
  Modal.confirm({
    title: '确认删除',
    content: `确定要删除联系人"${contact.name}"吗？`,
    okText: '删除',
    okType: 'danger',
    cancelText: '取消',
    onOk: async () => {
      try {
        await contactService.deleteContact(contact.id);
        message.success('删除成功');
        loadContacts();
        loadGroups(); // 刷新分组计数
      } catch (error) {
        message.error(error.msg || '删除失败');
      }
    },
  });
};

const handleDeleteGroup = (group) => {
  if (group.contact_count > 0) {
    Modal.warning({
      title: '无法删除',
      content: `该分组下还有 ${group.contact_count} 个联系人,请先移除联系人后再删除分组。`,
      okText: '知道了',
    });
    return;
  }

  Modal.confirm({
    title: '确认删除',
    content: `确定要删除分组"${group.name}"吗?`,
    okText: '删除',
    okType: 'danger',
    cancelText: '取消',
    onOk: async () => {
      try {
        await groupService.deleteGroup(group.id);
        message.success('删除成功');
        if (selectedGroupId.value === group.id) {
          selectedGroupId.value = null;
          loadContacts();
        }
        loadGroups();
      } catch (error) {
        message.error(error.msg || '删除失败');
      }
    },
  });
};

const handleSearch = () => {
  loadContacts();
};

onMounted(() => {
  loadContacts();
  loadGroups();
});
</script>

<style scoped>
.address-book-container {
  display: flex;
  gap: 24px;
  height: calc(100vh - 140px); /* Adjust based on header height */
  min-height: 600px;
}

/* Sidebar Styles */
.group-sidebar {
  width: 260px;
  flex-shrink: 0;
  display: flex;
  flex-direction: column;
  background: rgba(255, 255, 255, 0.8);
}

.sidebar-header {
  padding: 20px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1px solid rgba(0, 0, 0, 0.06);
}

.sidebar-title {
  margin: 0;
  font-size: 16px;
  font-weight: 600;
  color: #4b5563;
}

.group-list {
  flex: 1;
  overflow-y: auto;
  padding: 12px;
}

.group-item {
  display: flex;
  align-items: center;
  padding: 10px 12px;
  margin-bottom: 4px;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.2s;
  color: #4b5563;
  position: relative;
}

.group-item:hover {
  background: rgba(0, 0, 0, 0.03);
}

.group-item.active {
  background: rgba(79, 70, 229, 0.1);
  color: #4f46e5;
  font-weight: 500;
}

.group-icon {
  margin-right: 12px;
  font-size: 16px;
}

.group-name {
  flex: 1;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.group-count {
  font-size: 12px;
  color: #9ca3af;
  background: rgba(0, 0, 0, 0.03);
  padding: 2px 8px;
  border-radius: 10px;
}

.group-item.active .group-count {
  background: rgba(79, 70, 229, 0.1);
  color: #4f46e5;
}

.group-actions {
  display: flex;
  gap: 8px;
}

.action-icon {
  font-size: 14px;
  color: #6b7280;
  padding: 4px;
  border-radius: 4px;
  transition: all 0.2s;
}

.action-icon:hover {
  background: rgba(0, 0, 0, 0.05);
  color: #4f46e5;
}

.action-icon.delete:hover {
  color: #ef4444;
}

/* Main Content Styles */
.contacts-main {
  flex: 1;
  display: flex;
  flex-direction: column;
  background: rgba(255, 255, 255, 0.6);
  overflow: hidden;
}

.main-header {
  padding: 20px 24px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1px solid rgba(0, 0, 0, 0.06);
}

.header-left {
  display: flex;
  align-items: baseline;
  gap: 12px;
}

.current-group-title {
  margin: 0;
  font-size: 20px;
  font-weight: 600;
  color: #1f2937;
}

.contact-count-badge {
  font-size: 13px;
  color: #6b7280;
}

.header-actions {
  display: flex;
  gap: 12px;
  align-items: center;
}

.custom-search {
  width: 240px !important;
}

.add-btn {
  background: #4f46e5;
  border-color: #4f46e5;
  box-shadow: 0 4px 12px rgba(79, 70, 229, 0.3);
}

.add-btn:hover {
  background: #4338ca;
  border-color: #4338ca;
}

.contacts-content {
  flex: 1;
  overflow-y: auto;
  padding: 24px;
}

.contacts-grid-wrapper {
  height: 100%;
}

.empty-state {
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
}
</style>
