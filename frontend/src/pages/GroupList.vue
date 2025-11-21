<template>
  <Layout>
    <div class="page-container">
      <div class="glass-panel content-panel">
        <div class="panel-header">
          <div class="header-left">
            <h2 class="panel-title">分组管理</h2>
            <span class="panel-subtitle">管理您的联系人分组</span>
          </div>
          <a-button type="primary" class="add-btn" @click="showAddModal">
            <template #icon><PlusOutlined /></template>
            添加分组
          </a-button>
        </div>

        <Loading v-if="loading" tip="加载分组中..." />

        <div v-else-if="groups.length === 0" class="empty-state">
          <a-empty
            image="https://gw.alipayobjects.com/zos/antfincdn/ZHrcdLPrvN/empty.svg"
            :image-style="{ height: '160px' }"
            description="暂无分组"
          >
            <template #description>
              <span class="empty-text">还没有创建任何分组</span>
            </template>
            <a-button type="primary" @click="showAddModal">
              创建第一个分组
            </a-button>
          </a-empty>
        </div>

        <a-list
          v-else
          item-layout="horizontal"
          :data-source="groups"
          class="group-list"
        >
          <template #renderItem="{ item }">
            <a-list-item class="group-item">
              <template #actions>
                <a-button type="link" class="action-btn edit" @click="showEditModal(item)">
                  编辑
                </a-button>
                <a-button type="link" danger class="action-btn delete" @click="handleDelete(item)">
                  删除
                </a-button>
              </template>
              <a-list-item-meta>
                <template #title>
                  <div class="item-title">
                    <span class="group-name">{{ item.name }}</span>
                    <a-tag v-if="item.contact_count > 0" color="processing" class="count-tag">
                      {{ item.contact_count }} 联系人
                    </a-tag>
                    <a-tag v-else class="count-tag empty">空分组</a-tag>
                  </div>
                </template>
                <template #description>
                  <span class="item-desc">{{ item.description || '暂无描述' }}</span>
                </template>
                <template #avatar>
                  <div class="group-icon">
                    <FolderOutlined />
                  </div>
                </template>
              </a-list-item-meta>
            </a-list-item>
          </template>
        </a-list>
      </div>

      <GroupModal
        v-model:open="modalVisible"
        :group="currentGroup"
        @success="loadGroups"
      />
    </div>
  </Layout>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { message, Modal } from 'ant-design-vue';
import { PlusOutlined, FolderOutlined } from '@ant-design/icons-vue';
import Layout from '../components/Layout.vue';
import Loading from '../components/Loading.vue';
import GroupModal from '../components/GroupModal.vue';
import groupService from '../services/groupService';

const groups = ref([]);
const loading = ref(true);
const modalVisible = ref(false);
const currentGroup = ref(null);

const loadGroups = async () => {
  loading.value = true;
  try {
    groups.value = await groupService.getGroups();
  } catch (error) {
    message.error(error.msg || '加载分组失败');
  } finally {
    loading.value = false;
  }
};

const showAddModal = () => {
  currentGroup.value = null;
  modalVisible.value = true;
};

const showEditModal = (group) => {
  currentGroup.value = group;
  modalVisible.value = true;
};

const handleDelete = (group) => {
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
        loadGroups();
      } catch (error) {
        message.error(error.msg || '删除失败');
      }
    },
  });
};

onMounted(() => {
  loadGroups();
});
</script>

<style scoped>
.page-container {
  padding-top: 20px;
}

.content-panel {
  padding: 0;
  overflow: hidden;
}

.panel-header {
  padding: 24px 32px;
  border-bottom: 1px solid rgba(0, 0, 0, 0.06);
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.header-left {
  display: flex;
  flex-direction: column;
}

.panel-title {
  margin: 0;
  font-size: 20px;
  font-weight: 600;
  color: #1f2937;
}

.panel-subtitle {
  font-size: 14px;
  color: #6b7280;
  margin-top: 4px;
}

.add-btn {
  height: 40px;
  padding: 0 24px;
  border-radius: 8px;
  font-weight: 500;
  box-shadow: 0 4px 12px rgba(79, 70, 229, 0.3);
  background: #4f46e5;
  border-color: #4f46e5;
}

.add-btn:hover {
  background: #4338ca;
  border-color: #4338ca;
}

.empty-state {
  padding: 60px 0;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.empty-text {
  color: #6b7280;
  margin-bottom: 16px;
  display: block;
}

.group-list {
  padding: 0;
}

.group-item {
  padding: 20px 32px;
  transition: background-color 0.2s;
  border-bottom: 1px solid rgba(0, 0, 0, 0.03);
}

.group-item:hover {
  background-color: rgba(249, 250, 251, 0.5);
}

.group-item:last-child {
  border-bottom: none;
}

.group-icon {
  width: 48px;
  height: 48px;
  background: rgba(79, 70, 229, 0.1);
  color: #4f46e5;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24px;
}

.item-title {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 4px;
}

.group-name {
  font-size: 16px;
  font-weight: 600;
  color: #1f2937;
}

.count-tag {
  border: none;
  border-radius: 6px;
}

.count-tag.empty {
  background: #f3f4f6;
  color: #9ca3af;
}

.item-desc {
  color: #6b7280;
  font-size: 14px;
}

.action-btn {
  padding: 0 12px;
}

.action-btn.edit {
  color: #4f46e5;
}

.action-btn.edit:hover {
  color: #4338ca;
}
</style>
