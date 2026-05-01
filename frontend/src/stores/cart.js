import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { createOrder } from '@/api/order'

export const useCartStore = defineStore('cart', () => {
  const items = ref([])
  const tableNumber = ref('')

  const totalCount = computed(() => items.value.reduce((sum, i) => sum + i.quantity, 0))
  const totalPrice = computed(() => items.value.reduce((sum, i) => sum + i.price * i.quantity, 0))

  function addItem(dish) {
    const exist = items.value.find(i => i.id === dish.id)
    if (exist) {
      exist.quantity++
    } else {
      items.value.push({ ...dish, quantity: 1 })
    }
  }

  function removeItem(dishId) {
    items.value = items.value.filter(i => i.id !== dishId)
  }

  function changeQuantity(dishId, quantity) {
    const item = items.value.find(i => i.id === dishId)
    if (item) {
      item.quantity = Math.max(1, quantity)
    }
  }

  async function submitOrder() {
    const orderItems = items.value.map(i => ({
      dish_id: i.id,
      name: i.name,
      price: i.price,
      quantity: i.quantity,
      subtotal: i.price * i.quantity
    }))
    const res = await createOrder({
      items: orderItems,
      total_price: totalPrice.value,
      table_number: tableNumber.value
    })
    clearCart()
    return res
  }

  function clearCart() {
    items.value = []
    tableNumber.value = ''
  }

  return { items, tableNumber, totalCount, totalPrice, addItem, removeItem, changeQuantity, submitOrder, clearCart }
})
