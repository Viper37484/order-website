<template>
  <div class="admin-layout">
    <aside class="sidebar" :class="{ open: sidebarOpen }">
      <div class="sidebar-logo" @click="$router.push('/admin')">后台</div>
      <nav class="sidebar-nav">
        <router-link to="/admin" @click="closeSidebar">仪表盘</router-link>
        <router-link to="/admin/dishes" @click="closeSidebar">菜品</router-link>
        <router-link to="/admin/categories" @click="closeSidebar">分类</router-link>
        <router-link to="/admin/orders" @click="closeSidebar">订单</router-link>
      </nav>
      <div class="sidebar-foot">
        <button @click="$router.push('/')" class="back-btn">← 返回首页</button>
      </div>
    </aside>
    <div class="toolbar" @click="sidebarOpen=!sidebarOpen">
      <span>☰</span> <span class="toolbar-title">{{ route.meta.title }}</span>
    </div>
    <main class="admin-main">
      <router-view />
    </main>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRoute } from 'vue-router'
const route = useRoute()
const sidebarOpen = ref(false)
function closeSidebar() { sidebarOpen.value = false }
</script>

<style scoped>
.admin-layout { display: flex; min-height: 100vh; }
.sidebar {
  width: 180px; background: var(--bg-secondary); border-right: 1px solid var(--border);
  display: flex; flex-direction: column; flex-shrink: 0; transition: transform var(--transition-base);
}
.sidebar-logo { padding: 16px; font-size: 16px; font-weight: 700; text-align: center; cursor: pointer; border-bottom: 1px solid var(--border); }
.sidebar-nav { flex: 1; padding: var(--space-sm); display: flex; flex-direction: column; gap: 2px; }
.sidebar-nav a { padding: 8px 12px; border-radius: var(--radius-sm); font-size: 13px; color: var(--text-secondary); transition: background var(--transition-fast); }
.sidebar-nav a:hover { background: var(--bg-hover); color: var(--text-primary); }
.sidebar-nav a.router-link-active { background: var(--accent-light); color: var(--accent); font-weight: 500; }
.sidebar-foot { padding: var(--space-md); border-top: 1px solid var(--border); }
.back-btn { width: 100%; padding: 6px; border-radius: var(--radius-sm); border: 1px solid var(--border); background: transparent; color: var(--text-secondary); font-size: 12px; cursor: pointer; }
.back-btn:hover { border-color: var(--accent); color: var(--accent); }
.toolbar { display: none; }
.admin-main { flex: 1; padding: var(--space-lg); background: var(--bg-primary); overflow-y: auto; }

@media (max-width: 768px) {
  .sidebar { position: fixed; left: 0; top: 0; bottom: 0; z-index: 300; transform: translateX(-100%); }
  .sidebar.open { transform: translateX(0); }
  .toolbar { display: flex; align-items: center; gap: 12px; padding: 10px 14px; background: var(--bg-secondary); border-bottom: 1px solid var(--border); position: sticky; top: 0; z-index: 50; cursor: pointer; font-size: 14px; user-select: none; }
  .admin-main { padding: var(--space-md); }
}
</style>
