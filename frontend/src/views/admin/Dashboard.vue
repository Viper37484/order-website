<template>
  <div class="dashboard"><h2>仪表盘</h2><div class="stats-grid"><div v-for="s in stats" :key="s.label" class="stat"><span class="stat-val">{{s.value}}</span><span class="stat-lbl">{{s.label}}</span></div></div></div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getStats } from '@/api/admin'
const stats = ref([])
onMounted(async () => { const r = await getStats(); const d = r.data
  stats.value = [{label:'菜品',value:d.dish_count},{label:'订单',value:d.order_count},{label:'待处理',value:d.pending_count},{label:'已完成',value:d.completed_count},{label:'营业额',value:'¥'+d.total_revenue.toFixed(2)}] })
</script>

<style scoped>
.dashboard h2 { font-size: 18px; font-weight: 600; margin-bottom: 16px; }
.stats-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 12px; }
.stat { background: var(--bg-secondary); border: 1px solid var(--border); border-radius: var(--radius-md); padding: 20px 16px; text-align: center; }
.stat-val { display: block; font-size: 24px; font-weight: 700; color: var(--accent); }
.stat-lbl { font-size: 12px; color: var(--text-tertiary); margin-top: 2px; }
</style>
