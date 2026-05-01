<template>
  <div class="auth-page">
    <div class="auth-card">
      <h2>注册</h2>
      <p class="auth-sub">创建账号，开始点菜</p>
      <el-form :model="form" :rules="rules" ref="formRef" label-width="0" size="large">
        <el-form-item prop="username">
          <el-input v-model="form.username" placeholder="用户名" />
        </el-form-item>
        <el-form-item prop="phone">
          <el-input v-model="form.phone" placeholder="手机号（选填）" />
        </el-form-item>
        <el-form-item prop="password">
          <el-input v-model="form.password" type="password" placeholder="密码（至少6位）" show-password />
        </el-form-item>
        <el-form-item prop="confirmPassword">
          <el-input v-model="form.confirmPassword" type="password" placeholder="确认密码" show-password />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" style="width:100%;border-radius:8px" @click="handleRegister" :loading="loading">注册</el-button>
        </el-form-item>
      </el-form>
      <p class="switch-text">已有账号？<router-link to="/login">登录</router-link></p>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { useUserStore } from '@/stores/user'

const userStore = useUserStore()
const router = useRouter()
const formRef = ref(null)
const loading = ref(false)
const form = reactive({ username: '', phone: '', password: '', confirmPassword: '' })
const rules = {
  username: [{ required: true, message: '请输入用户名', trigger: 'blur' }],
  password: [{ required: true, message: '请输入密码', trigger: 'blur' }, { min: 6, message: '密码至少6位', trigger: 'blur' }],
  confirmPassword: [{ required: true, message: '请确认密码', trigger: 'blur' }, { validator: (_, v, cb) => v !== form.password ? cb(new Error('两次密码不一致')) : cb(), trigger: 'blur' }]
}
async function handleRegister() {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return
  loading.value = true
  try { await userStore.register(form.username, form.password, form.phone); ElMessage.success('注册成功'); router.push('/') }
  finally { loading.value = false }
}
</script>

<style scoped>
.auth-page { min-height: calc(100vh - 52px); display: flex; align-items: center; justify-content: center; padding: var(--space-md); }
.auth-card { background: var(--bg-secondary); border: 1px solid var(--border); border-radius: var(--radius-lg); padding: var(--space-xl) var(--space-lg); width: 100%; max-width: 360px; }
.auth-card h2 { font-size: 22px; font-weight: 600; margin-bottom: 4px; text-align: center; }
.auth-sub { text-align: center; font-size: 13px; color: var(--text-tertiary); margin-bottom: var(--space-lg); }
.switch-text { text-align: center; font-size: 13px; color: var(--text-tertiary); margin-top: var(--space-sm); }
.switch-text a { color: var(--accent); }
</style>
