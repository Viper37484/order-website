<template>
  <header class="app-header">
    <div class="header-inner">
      <router-link to="/" class="logo">Menu</router-link>
      <div class="header-right">
        <div class="theme-tgl" @click="theme.toggle()" title="切换主题">
          <span v-if="theme.isDark">☀️</span>
          <span v-else>🌙</span>
        </div>
        <div class="mobile-toggle" @click="menuOpen = !menuOpen">☰</div>
        <nav class="nav-links" :class="{ open: menuOpen }">
          <router-link to="/orders" v-if="userStore.token" @click="menuOpen=false">订单</router-link>
          <router-link to="/profile" v-if="userStore.token" @click="menuOpen=false">我的</router-link>
          <router-link to="/login" v-if="!userStore.token" @click="menuOpen=false">登录</router-link>
          <span v-else class="nav-user">{{ userStore.user?.username }}</span>
          <span v-if="userStore.token" class="nav-logout" @click="handleLogout">退出</span>
        </nav>
      </div>
    </div>
  </header>
</template>

<script setup>
import { ref } from 'vue'
import { useUserStore } from '@/stores/user'
import { useThemeStore } from '@/stores/theme'
import { useRouter } from 'vue-router'

const theme = useThemeStore()
const userStore = useUserStore()
const router = useRouter()
const menuOpen = ref(false)

function handleLogout() {
  userStore.logout()
  menuOpen.value = false
  router.push('/')
}
</script>

<style scoped>
.app-header {
  position: sticky;
  top: 0;
  z-index: 100;
  background: var(--bg-secondary);
  border-bottom: 1px solid var(--border);
  backdrop-filter: blur(8px);
}
.header-inner {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 var(--space-md);
  height: 48px;
  display: flex;
  align-items: center;
  justify-content: space-between;
}
.logo {
  font-size: 17px;
  font-weight: 600;
  color: var(--text-primary);
  letter-spacing: -0.3px;
}
.logo:hover { color: var(--accent); }
.header-right {
  display: flex;
  align-items: center;
  gap: var(--space-sm);
}
.theme-tgl {
  width: 32px;
  height: 32px;
  border-radius: var(--radius-sm);
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  font-size: 15px;
  user-select: none;
  opacity: 0.7;
  transition: opacity var(--transition-fast), background var(--transition-fast);
}
.theme-tgl:hover { opacity: 1; background: var(--bg-hover); }
.mobile-toggle { display: none; font-size: 20px; cursor: pointer; user-select: none; }
.nav-links {
  display: flex;
  align-items: center;
  gap: var(--space-md);
  font-size: 13px;
}
.nav-links a { color: var(--text-secondary); font-weight: 450; }
.nav-links a:hover { color: var(--text-primary); }
.nav-user { color: var(--text-primary); font-weight: 500; }
.nav-logout { color: var(--text-tertiary); cursor: pointer; }
.nav-logout:hover { color: var(--danger); }

@media (max-width: 640px) {
  .mobile-toggle { display: block; }
  .nav-links {
    display: none;
    position: absolute;
    top: 48px;
    right: 0;
    left: 0;
    background: var(--bg-secondary);
    flex-direction: column;
    padding: var(--space-md);
    gap: var(--space-sm);
    border-bottom: 1px solid var(--border);
  }
  .nav-links.open { display: flex; }
}
</style>
