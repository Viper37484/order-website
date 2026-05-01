<template>
  <div id="app-root">
    <AppHeader v-if="!isAdminRoute" />
    <main class="main-content">
      <router-view v-slot="{ Component }">
        <transition name="fade" mode="out-in">
          <component :is="Component" />
        </transition>
      </router-view>
    </main>
    <ChatWidget />
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { useThemeStore } from '@/stores/theme'
import AppHeader from '@/components/AppHeader.vue'
import ChatWidget from '@/components/ChatWidget.vue'

const route = useRoute()
const isAdminRoute = computed(() => route.path.startsWith('/admin'))

useThemeStore()
</script>

<style>
.main-content {
  min-height: calc(100vh - 52px);
}
</style>
