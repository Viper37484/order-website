<template>
  <div class="profile-page">
    <h2 class="page-title">个人中心</h2>
    <div class="profile-card" v-if="user" v-loading="loading">
      <el-form :model="form" label-width="65px" size="default">
        <el-form-item label="用户名"><el-input v-model="form.username" disabled /></el-form-item>
        <el-form-item label="手机号"><el-input v-model="form.phone" placeholder="请输入手机号" /></el-form-item>
        <el-form-item label="新密码"><el-input v-model="form.password" type="password" placeholder="留空不修改" show-password /></el-form-item>
        <el-form-item label="角色"><span class="role-tag" :class="user.role">{{ user.role === 'admin' ? '管理员' : '用户' }}</span></el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleUpdate" :loading="updating">保存</el-button>
          <el-button v-if="user.role==='admin'" @click="$router.push('/admin')">管理后台</el-button>
        </el-form-item>
      </el-form>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { useUserStore } from '@/stores/user'
import { updateProfile } from '@/api/user'
const userStore = useUserStore()
const user = ref(null)
const loading = ref(false)
const updating = ref(false)
const form = reactive({ username: '', phone: '', password: '' })
async function loadProfile() {
  loading.value=true
  try { await userStore.fetchUser(); user.value=userStore.user; if(user.value){form.username=user.value.username;form.phone=user.value.phone} }
  finally { loading.value=false }
}
async function handleUpdate() {
  updating.value=true
  try { const data={phone:form.phone}; if(form.password) data.password=form.password; const res=await updateProfile(data); userStore.user=res.data; ElMessage.success('修改成功'); form.password='' }
  finally { updating.value=false }
}
onMounted(loadProfile)
</script>

<style scoped>
.profile-page { max-width: 480px; margin: 0 auto; padding: var(--space-md); }
.page-title { font-size: 20px; font-weight: 600; margin-bottom: var(--space-md); }
.profile-card { background: var(--bg-secondary); border: 1px solid var(--border); border-radius: var(--radius-md); padding: var(--space-lg) var(--space-md); }
.role-tag { font-size: 12px; padding: 2px 10px; border-radius: var(--radius-full); }
.role-tag.admin { background: var(--accent-light); color: var(--accent); }
.role-tag.user { background: var(--bg-tertiary); color: var(--text-secondary); }
</style>
