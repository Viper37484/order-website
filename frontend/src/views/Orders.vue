<template>
  <div class="orders-page">
    <h2 class="page-title">我的订单</h2>
    <div v-for="order in orders" :key="order.id" class="order-card" @click="showDetail(order)">
      <div class="order-row1">
        <span class="order-id">#{{ order.id }}</span>
        <span class="order-badge" :class="'status-'+order.status">{{ statusText(order.status) }}</span>
      </div>
      <div class="order-items-tags">
        <span v-for="item in order.items" :key="item.dish_id" class="order-item-chip">{{ item.name }} x{{ item.quantity }}</span>
      </div>
      <div class="order-row2">
        <span class="order-time">{{ order.created_at?.slice(0, 16) }}</span>
        <span class="order-total">&yen;{{ order.total_price.toFixed(2) }}</span>
      </div>
    </div>
    <div class="empty-block" v-if="orders.length===0 && !loading">
      <p>暂无订单</p>
      <el-button type="primary" @click="$router.push('/')">去点菜</el-button>
    </div>
    <el-pagination v-if="total>pageSize" v-model:current-page="page" :page-size="pageSize" :total="total" layout="prev,pager,next" @current-change="loadOrders" small style="justify-content:center;margin-top:16px" />
    <el-dialog v-model="detailVisible" title="订单详情" width="92%">
      <div v-if="detailOrder" class="detail-inner">
        <p>订单号：<strong>#{{ detailOrder.id }}</strong> &nbsp; <span class="order-badge" :class="'status-'+detailOrder.status">{{ statusText(detailOrder.status) }}</span></p>
        <p>桌号：{{ detailOrder.table_number || '未指定' }} &nbsp; | &nbsp; 时间：{{ detailOrder.created_at?.slice(0,16) }}</p>
        <p>合计：<strong>&yen;{{ detailOrder.total_price.toFixed(2) }}</strong></p>
        <div class="detail-items"><p class="detail-subtitle">菜品</p>
          <div v-for="item in detailOrder.items" :key="item.dish_id" class="detail-row">{{ item.name }} x{{ item.quantity }} — &yen;{{ item.subtotal?.toFixed(2) }}</div>
        </div>
      </div>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getMyOrders } from '@/api/user'
import { getOrders as getOrdersApi } from '@/api/order'
const orders = ref([])
const loading = ref(false)
const page = ref(1)
const pageSize = ref(10)
const total = ref(0)
const detailVisible = ref(false)
const detailOrder = ref(null)
function statusText(s) { const m={pending:'待处理',confirmed:'已确认',completed:'已完成',cancelled:'已取消'}; return m[s]||s }
async function loadOrders() {
  loading.value=true
  try { const token=localStorage.getItem('token'); const api=token?getMyOrders:getOrdersApi; const res=await api({page:page.value,page_size:pageSize.value}); orders.value=res.data.list; total.value=res.data.total }
  finally { loading.value=false }
}
function showDetail(o) { detailOrder.value=o; detailVisible.value=true }
onMounted(loadOrders)
</script>

<style scoped>
.orders-page { max-width: 640px; margin: 0 auto; padding: var(--space-md); }
.page-title { font-size: 20px; font-weight: 600; margin-bottom: var(--space-md); }
.order-card {
  background: var(--bg-secondary); border: 1px solid var(--border);
  border-radius: var(--radius-md); padding: var(--space-md);
  margin-bottom: var(--space-sm); cursor: pointer;
  transition: border-color var(--transition-fast);
}
.order-card:hover { border-color: var(--accent); }
.order-row1 { display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px; }
.order-id { font-weight: 600; font-size: 13px; }
.order-badge { font-size: 11px; padding: 1px 8px; border-radius: var(--radius-full); font-weight: 500; }
.status-pending { background: rgba(245,158,11,0.12); color: #b45309; }
.status-confirmed { background: rgba(16,163,127,0.12); color: var(--accent); }
.status-completed { background: var(--bg-tertiary); color: var(--text-tertiary); }
.status-cancelled { background: rgba(239,68,68,0.1); color: var(--danger); }
body.dark .status-pending { color: #fbbf24; }
.order-items-tags { display: flex; flex-wrap: wrap; gap: 4px; margin-bottom: 8px; }
.order-item-chip { background: var(--bg-tertiary); padding: 1px 8px; border-radius: var(--radius-full); font-size: 11px; color: var(--text-secondary); }
.order-row2 { display: flex; justify-content: space-between; font-size: 12px; color: var(--text-tertiary); }
.order-total { font-size: 15px; font-weight: 700; color: var(--text-primary); }
.empty-block { text-align: center; padding: 80px 0; color: var(--text-tertiary); }
.empty-block p { margin-bottom: var(--space-md); }
.detail-inner p { margin-bottom: 4px; font-size: 13px; }
.detail-subtitle { font-weight: 600; margin-top: 10px; }
.detail-row { padding: 3px 0; font-size: 12px; color: var(--text-secondary); }
</style>
