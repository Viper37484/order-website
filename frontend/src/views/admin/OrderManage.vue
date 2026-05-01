<template>
  <div class="order-mgr"><h2>订单管理</h2>
    <div class="fbar"><el-radio-group v-model="sf" @change="load" size="small"><el-radio-button value="">全部</el-radio-button><el-radio-button value="pending">待处理</el-radio-button><el-radio-button value="confirmed">已确认</el-radio-button><el-radio-button value="completed">已完成</el-radio-button><el-radio-button value="cancelled">已取消</el-radio-button></el-radio-group></div>
    <div class="twrap"><el-table :data="orders" border stripe size="small">
      <el-table-column prop="id" label="ID" width="50"/><el-table-column prop="username" label="用户" width="75"/>
      <el-table-column label="菜品" min-width="150"><template #default="{row}"><span v-for="i in row.items" :key="i.dish_id" class="chip">{{i.name}}x{{i.quantity}}</span></template></el-table-column>
      <el-table-column label="总价" width="75"><template #default="{row}">&yen;{{row.total_price.toFixed(2)}}</template></el-table-column>
      <el-table-column label="状态" width="75"><template #default="{row}"><span class="badge" :class="'s-'+row.status">{{stxt(row.status)}}</span></template></el-table-column>
      <el-table-column label="时间" width="130"><template #default="{row}">{{row.created_at?.slice(0,16)}}</template></el-table-column>
      <el-table-column label="操作" width="110" fixed="right"><template #default="{row}"><el-select v-if="row.status!=='completed'&&row.status!=='cancelled'" :model-value="row.status" size="small" @change="v=>hs(row.id,v)"><el-option label="确认" value="confirmed"/><el-option label="完成" value="completed"/><el-option label="取消" value="cancelled"/></el-select></template></el-table-column>
    </el-table></div>
    <el-pagination v-if="total>ps" v-model:current-page="p" :page-size="ps" :total="total" layout="prev,pager,next" @current-change="load" small style="margin-top:12px;justify-content:center"/>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { getAdminOrders, updateOrderStatus } from '@/api/admin'
const orders=ref([]), p=ref(1), ps=ref(10), total=ref(0), sf=ref('')
const stxt=s=>{const m={pending:'待处理',confirmed:'已确认',completed:'已完成',cancelled:'已取消'};return m[s]||s}
async function load(){const params={page:p.value,page_size:ps.value};if(sf.value)params.status=sf.value;const r=await getAdminOrders(params);orders.value=r.data.list;total.value=r.data.total}
async function hs(id,s){await updateOrderStatus(id,{status:s});ElMessage.success('已更新');load()}
onMounted(load)
</script>

<style scoped>
h2{font-size:18px;font-weight:600;margin-bottom:12px}.fbar{margin-bottom:12px;overflow-x:auto}.twrap{overflow-x:auto;background:var(--bg-secondary);border:1px solid var(--border);border-radius:var(--radius-md)}.chip{background:var(--bg-tertiary);padding:1px 6px;border-radius:var(--radius-full);font-size:11px;color:var(--text-secondary);margin-right:3px}.badge{font-size:11px;padding:1px 8px;border-radius:var(--radius-full);font-weight:500}.s-pending{background:rgba(245,158,11,.12);color:#b45309}.s-confirmed{background:rgba(16,163,127,.12);color:var(--accent)}.s-completed{background:var(--bg-tertiary);color:var(--text-tertiary)}.s-cancelled{background:rgba(239,68,68,.1);color:var(--danger)}body.dark .s-pending{color:#fbbf24}
</style>
