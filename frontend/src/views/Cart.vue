<template>
  <div class="cart-page">
    <h2 class="page-title">购物车</h2>
    <div class="empty-block" v-if="cart.items.length === 0">
      <div class="empty-icon">🛒</div>
      <p>购物车是空的</p>
      <el-button type="primary" @click="$router.push('/')">去点菜</el-button>
    </div>
    <template v-else>
      <div class="table-field">
        <label>桌号</label>
        <el-input v-model="cart.tableNumber" placeholder="选填" size="default" />
      </div>
      <div class="cart-list-card">
        <div v-for="item in cart.items" :key="item.id" class="cart-item">
          <div class="item-img-wrap">
            <img :src="item.image || placeholder" class="item-img" />
          </div>
          <div class="item-mid">
            <span class="item-name">{{ item.name }}</span>
            <span class="item-unit">&yen;{{ item.price }}</span>
          </div>
          <div class="item-qty-wrap">
            <span class="qty-btn" @click="cart.changeQuantity(item.id, Math.max(1,item.quantity-1))">−</span>
            <span class="qty-num">{{ item.quantity }}</span>
            <span class="qty-btn" @click="cart.changeQuantity(item.id, item.quantity+1)">+</span>
          </div>
          <span class="item-subtotal">&yen;{{ (item.price*item.quantity).toFixed(2) }}</span>
          <span class="item-del" @click="cart.removeItem(item.id)">×</span>
        </div>
      </div>
      <div class="cart-bottom-bar">
        <span class="total-label">合计 <strong>&yen;{{ cart.totalPrice.toFixed(2) }}</strong></span>
        <el-button type="primary" size="large" @click="handleSubmit" :loading="submitting">提交订单</el-button>
      </div>
    </template>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import { useCartStore } from '@/stores/cart'
const cart = useCartStore()
const router = useRouter()
const submitting = ref(false)
const placeholder = 'data:image/svg+xml,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="60" height="60" fill="#ddd"><rect width="60" height="60"/><text x="50%" y="50%" dominant-baseline="middle" text-anchor="middle" fill="#999" font-size="10">图</text></svg>')

async function handleSubmit() {
  try { await ElMessageBox.confirm('确认提交订单？', '提示', { type: 'warning' }) } catch { return }
  submitting.value = true
  try { await cart.submitOrder(); ElMessage.success('下单成功'); router.push('/orders') }
  finally { submitting.value = false }
}
</script>

<style scoped>
.cart-page { max-width: 640px; margin: 0 auto; padding: var(--space-md) var(--space-md) 120px; }
.page-title { font-size: 20px; font-weight: 600; margin-bottom: var(--space-md); }
.empty-block { text-align: center; padding: 80px 0; color: var(--text-tertiary); }
.empty-icon { font-size: 48px; margin-bottom: 12px; opacity: 0.5; }
.empty-block p { margin-bottom: var(--space-md); }
.table-field { display: flex; align-items: center; gap: var(--space-sm); margin-bottom: var(--space-md); font-size: 13px; color: var(--text-secondary); }
.table-field label { flex-shrink: 0; }
.table-field .el-input { flex: 1; }
.cart-list-card { background: var(--bg-secondary); border: 1px solid var(--border); border-radius: var(--radius-md); overflow: hidden; }
.cart-item { display: flex; align-items: center; gap: var(--space-sm); padding: var(--space-sm) var(--space-md); border-bottom: 1px solid var(--border-light); }
.cart-item:last-child { border-bottom: none; }
.item-img-wrap { width: 50px; height: 50px; border-radius: var(--radius-sm); overflow: hidden; background: var(--bg-tertiary); flex-shrink: 0; }
.item-img { width: 100%; height: 100%; object-fit: cover; }
.item-mid { flex: 1; min-width: 0; }
.item-name { display: block; font-size: 13px; font-weight: 500; color: var(--text-primary); }
.item-unit { font-size: 11px; color: var(--text-tertiary); }
.item-qty-wrap { display: flex; align-items: center; gap: 4px; }
.qty-btn { width: 24px; height: 24px; border-radius: 50%; border: 1px solid var(--border); display: flex; align-items: center; justify-content: center; cursor: pointer; font-size: 15px; user-select: none; color: var(--text-secondary); }
.qty-btn:hover { border-color: var(--accent); color: var(--accent); }
.qty-num { min-width: 22px; text-align: center; font-weight: 600; font-size: 13px; }
.item-subtotal { min-width: 50px; text-align: right; font-weight: 600; font-size: 14px; color: var(--text-primary); }
.item-del { font-size: 17px; color: var(--text-tertiary); cursor: pointer; padding: 0 4px; }
.item-del:hover { color: var(--danger); }
.cart-bottom-bar {
  position: fixed; bottom: 0; left: 0; right: 0;
  background: var(--bg-secondary); border-top: 1px solid var(--border);
  padding: 12px var(--space-md);
  display: flex; align-items: center; justify-content: space-between;
}
.total-label { font-size: 14px; color: var(--text-secondary); }
.total-label strong { font-size: 20px; color: var(--text-primary); }
</style>
