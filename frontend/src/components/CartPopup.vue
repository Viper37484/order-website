<template>
  <div class="cart-fab" v-if="cart.totalCount > 0">
    <div class="cart-bar" @click="visible = !visible">
      <div class="cart-summary">
        <div class="cart-icon-badge">
          <span class="cart-emoji">🛒</span>
          <span class="cart-badge">{{ cart.totalCount }}</span>
        </div>
        <span class="cart-price">&yen;{{ cart.totalPrice.toFixed(2) }}</span>
      </div>
      <button class="checkout-btn" @click.stop="goCheckout">去下单</button>
    </div>
    <transition name="slide-up">
      <div class="cart-panel" v-if="visible">
        <div class="cart-panel-top">
          <span>购物车</span>
          <span class="clear-link" @click="cart.clearCart()">清空</span>
        </div>
        <div class="cart-list">
          <div v-for="item in cart.items" :key="item.id" class="cart-row">
            <span class="cart-row-name">{{ item.name }}</span>
            <div class="cart-row-qty">
              <span class="qty-step" @click.stop="cart.changeQuantity(item.id, Math.max(1,item.quantity-1))">−</span>
              <span class="qty-val">{{ item.quantity }}</span>
              <span class="qty-step" @click.stop="cart.changeQuantity(item.id, item.quantity+1)">+</span>
            </div>
            <span class="cart-row-sub">&yen;{{ (item.price*item.quantity).toFixed(2) }}</span>
          </div>
        </div>
      </div>
    </transition>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useCartStore } from '@/stores/cart'
import { useRouter } from 'vue-router'
const cart = useCartStore()
const router = useRouter()
const visible = ref(false)
function goCheckout() { router.push('/cart'); visible.value = false }
</script>

<style scoped>
.cart-fab { position: fixed; bottom: 0; left: 0; right: 0; z-index: 200; }
.cart-bar {
  display: flex; align-items: center; justify-content: space-between;
  padding: 10px var(--space-md); background: var(--bg-secondary);
  border-top: 1px solid var(--border); cursor: pointer;
}
.cart-summary { display: flex; align-items: center; gap: var(--space-sm); }
.cart-icon-badge { position: relative; }
.cart-emoji { font-size: 20px; }
.cart-badge {
  position: absolute; top: -8px; right: -10px;
  background: var(--accent); color: #fff; border-radius: var(--radius-full);
  min-width: 17px; height: 17px; font-size: 10px;
  display: flex; align-items: center; justify-content: center; font-weight: 600;
}
.cart-price { font-size: 17px; font-weight: 700; color: var(--text-primary); }
.checkout-btn {
  padding: 6px 16px; border-radius: var(--radius-full); border: none;
  background: var(--accent); color: #fff; font-size: 13px; cursor: pointer;
  font-weight: 500; transition: opacity var(--transition-fast);
}
.checkout-btn:active { opacity: 0.85; }
.cart-panel {
  background: var(--bg-secondary); border-top: 1px solid var(--border);
  max-height: 300px; overflow-y: auto;
}
.cart-panel-top {
  display: flex; justify-content: space-between;
  padding: var(--space-sm) var(--space-md);
  font-size: 13px; font-weight: 600; color: var(--text-primary);
}
.clear-link { color: var(--text-tertiary); cursor: pointer; font-size: 12px; font-weight: 400; }
.cart-row {
  display: flex; align-items: center; justify-content: space-between;
  padding: 8px var(--space-md); border-top: 1px solid var(--border-light);
  font-size: 13px;
}
.cart-row-name { flex: 1; min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; color: var(--text-primary); }
.cart-row-qty { display: flex; align-items: center; gap: 6px; margin: 0 var(--space-sm); }
.qty-step {
  width: 22px; height: 22px; border-radius: 50%; border: 1px solid var(--border);
  display: flex; align-items: center; justify-content: center;
  font-size: 14px; cursor: pointer; color: var(--text-secondary); user-select: none;
}
.qty-step:hover { border-color: var(--accent); color: var(--accent); }
.qty-val { min-width: 20px; text-align: center; font-weight: 600; }
.cart-row-sub { min-width: 55px; text-align: right; font-weight: 600; color: var(--text-primary); }
.slide-up-enter-active, .slide-up-leave-active { transition: max-height var(--transition-base), opacity var(--transition-base); }
.slide-up-enter-from, .slide-up-leave-to { max-height: 0; opacity: 0; }
</style>
