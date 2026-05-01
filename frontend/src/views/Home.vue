<template>
  <div class="home-page">
    <div class="search-section">
      <div class="search-box">
        <span class="search-icon">🔍</span>
        <input
          v-model="keyword"
          class="search-input"
          placeholder="搜索菜品名称或描述..."
          @input="onSearchInput"
        />
        <span v-if="keyword" class="search-clear" @click="keyword='';loadDishes()">✕</span>
      </div>
    </div>

    <div class="category-row">
      <span
        v-for="cat in categories"
        :key="cat.id"
        class="cat-chip"
        :class="{ active: activeCat === cat.id }"
        @click="toggleCat(cat.id)"
      >{{ cat.name }}</span>
      <span class="cat-chip" :class="{ active: sortBy !== 'default' }" @click="cycleSort">
        {{ sortLabel }} ⇅
      </span>
    </div>

    <div class="filter-bar">
      <div class="filter-group" v-for="g in filterGroups" :key="g.key">
        <span class="filter-label">{{ g.label }}</span>
        <div class="filter-chips">
          <span
            v-for="opt in g.options"
            :key="g.key + '-' + opt.value"
            class="filter-chip"
            :class="{ active: filters[g.key] === opt.value }"
            @click="toggleFilter(g.key, opt.value)"
          >{{ opt.label }}</span>
        </div>
      </div>
      <div class="filter-row-inline">
        <label class="cb-label">
          <input type="checkbox" v-model="filters.is_vegetarian" @change="loadDishes" />
          <span>素食</span>
        </label>
        <label class="cb-label">
          <input type="checkbox" v-model="filters.is_recommended" @change="loadDishes" />
          <span>推荐</span>
        </label>
      </div>
    </div>

    <div class="results-info" v-if="total > 0">
      <span>共 {{ total }} 道菜品</span>
      <span v-if="Object.values(filters).some(v => v)" class="clear-filters" @click="clearFilters">清除筛选</span>
    </div>

    <div class="dish-grid" v-loading="loading">
      <DishCard
        v-for="dish in dishes"
        :key="dish.id"
        :dish="dish"
        @add="handleAddToCart"
        @click="showDetail(dish)"
      />
    </div>

    <div class="empty-state" v-if="!loading && dishes.length === 0">
      <div class="empty-icon">🍽️</div>
      <p>暂无符合条件的美食</p>
      <span class="empty-link" @click="clearFilters">清除所有筛选条件</span>
    </div>

    <el-dialog v-model="detailVisible" :title="detailDish?.name" width="92%" :close-on-press-escape="true">
      <div v-if="detailDish" class="detail-body">
        <div class="detail-img-wrap" v-if="detailDish.image">
          <img :src="detailDish.image" class="detail-img" />
        </div>
        <div class="detail-info">
          <div class="detail-tags">
            <span class="tag tag-accent" v-if="detailDish.cuisine">{{ detailDish.cuisine }}</span>
            <span class="tag" v-for="t in detailDish.taste" :key="t">{{ t }}</span>
            <span class="tag" :class="calorieClass(detailDish.calories)">{{ calorieLabel(detailDish.calories) }}</span>
          </div>
          <div class="detail-price">&yen;{{ detailDish.price }}</div>
          <p class="detail-desc">{{ detailDish.description || '暂无描述' }}</p>
          <div class="detail-meta">
            <span v-if="detailDish.spiciness > 0">🌶️ {{ ['','微辣','中辣','辣','变态辣'][detailDish.spiciness] || '不辣' }}</span>
            <span v-if="detailDish.is_vegetarian">🥬 素食</span>
            <span v-if="detailDish.cooking_method">{{ detailDish.cooking_method }}</span>
          </div>
        </div>
      </div>
      <template #footer>
        <el-button type="primary" @click="handleAddToCart(detailDish); detailVisible = false">加入购物车</el-button>
      </template>
    </el-dialog>

    <CartPopup />
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, watch } from 'vue'
import { ElMessage } from 'element-plus'
import { getCategories, getDishes, getFilterOptions } from '@/api/menu'
import { useCartStore } from '@/stores/cart'
import DishCard from '@/components/DishCard.vue'
import CartPopup from '@/components/CartPopup.vue'

const cart = useCartStore()

const categories = ref([])
const dishes = ref([])
const total = ref(0)
const activeCat = ref(null)
const keyword = ref('')
const loading = ref(false)
const detailVisible = ref(false)
const detailDish = ref(null)
const sortBy = ref('default')
const sortLabel = ref('默认排序')

const filters = reactive({
  taste: '',
  cuisine: '',
  calories: '',
  spiciness: null,
  cooking_method: '',
  is_vegetarian: 0,
  is_recommended: 0
})

const filterGroups = ref([])

let searchTimer = null

const sortOptions = [
  { key: 'default', label: '默认排序' },
  { key: 'price_asc', label: '价格↑' },
  { key: 'price_desc', label: '价格↓' },
  { key: 'recommended', label: '推荐优先' }
]

function cycleSort() {
  const idx = sortOptions.findIndex(s => s.key === sortBy.value)
  const next = (idx + 1) % sortOptions.length
  sortBy.value = sortOptions[next].key
  sortLabel.value = sortOptions[next].label
  loadDishes()
}

function toggleCat(id) {
  activeCat.value = activeCat.value === id ? null : id
  loadDishes()
}

function toggleFilter(key, value) {
  if (filters[key] === value) {
    filters[key] = key === 'spiciness' ? null : ''
  } else {
    filters[key] = value
  }
  loadDishes()
}

function clearFilters() {
  Object.keys(filters).forEach(k => {
    filters[k] = k === 'spiciness' || k === 'is_vegetarian' || k === 'is_recommended' ? (k === 'spiciness' ? null : 0) : ''
  })
  activeCat.value = null
  keyword.value = ''
  sortBy.value = 'default'
  sortLabel.value = '默认排序'
  loadDishes()
}

function onSearchInput() {
  clearTimeout(searchTimer)
  searchTimer = setTimeout(loadDishes, 300)
}

async function loadDishes() {
  loading.value = true
  try {
    const params = {}
    if (activeCat.value) params.category_id = activeCat.value
    if (keyword.value) params.keyword = keyword.value
    if (sortBy.value !== 'default') params.sort_by = sortBy.value

    if (filters.taste) params.taste = filters.taste
    if (filters.cuisine) params.cuisine = filters.cuisine
    if (filters.calories) params.calories = filters.calories
    if (filters.spiciness !== null) params.spiciness = filters.spiciness
    if (filters.cooking_method) params.cooking_method = filters.cooking_method
    if (filters.is_vegetarian) params.is_vegetarian = 1
    if (filters.is_recommended) params.is_recommended = 1

    const res = await getDishes(params)
    dishes.value = res.data.list
    total.value = res.data.total
  } finally { loading.value = false }
}

async function loadFilterOptions() {
  const res = await getFilterOptions()
  const d = res.data
  filterGroups.value = [
    { key: 'taste', label: '口味', options: d.tastes.map(t => ({ value: t, label: t })) },
    { key: 'cuisine', label: '菜系', options: d.cuisines.map(c => ({ value: c, label: c })) },
    { key: 'calories', label: '热量', options: d.calories_options.map(c => ({ value: c, label: c })) },
    { key: 'spiciness', label: '辣度', options: d.spiciness_options },
    { key: 'cooking_method', label: '做法', options: d.method_options.map(m => ({ value: m, label: m })) },
  ]
}

function handleAddToCart(dish) {
  if (!dish) return
  cart.addItem({ id: dish.id, name: dish.name, price: dish.price, image: dish.image })
  ElMessage.success(`已添加 ${dish.name}`)
}

function showDetail(dish) {
  detailDish.value = dish
  detailVisible.value = true
}

function calorieClass(v) {
  return v === '低热量' ? 'tag-accent' : v === '高热量' ? 'tag-warn' : ''
}
function calorieLabel(v) {
  return v || '中等'
}

onMounted(async () => {
  const catRes = await getCategories()
  categories.value = catRes.data
  await loadFilterOptions()
  loadDishes()
})
</script>

<style scoped>
.home-page {
  max-width: 1200px;
  margin: 0 auto;
  padding: var(--space-md) var(--space-md) 100px;
}

/* Search */
.search-section { margin-bottom: var(--space-sm); }
.search-box {
  display: flex;
  align-items: center;
  background: var(--bg-secondary);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  padding: 0 var(--space-md);
  transition: border-color var(--transition-fast), box-shadow var(--transition-fast);
}
.search-box:focus-within {
  border-color: var(--accent);
  box-shadow: 0 0 0 3px var(--accent-light);
}
.search-icon { font-size: 15px; opacity: 0.5; margin-right: var(--space-sm); }
.search-input {
  flex: 1;
  border: none;
  outline: none;
  background: transparent;
  padding: 10px 0;
  font-size: 14px;
  color: var(--text-primary);
}
.search-input::placeholder { color: var(--text-tertiary); }
.search-clear { cursor: pointer; opacity: 0.4; font-size: 13px; padding: var(--space-xs); }
.search-clear:hover { opacity: 0.8; }

/* Category row */
.category-row {
  display: flex;
  gap: var(--space-xs);
  margin-bottom: var(--space-md);
  overflow-x: auto;
  padding-bottom: 2px;
  -webkit-overflow-scrolling: touch;
}
.cat-chip {
  flex-shrink: 0;
  padding: 5px 14px;
  border-radius: var(--radius-full);
  font-size: 13px;
  color: var(--text-secondary);
  background: var(--bg-secondary);
  border: 1px solid var(--border);
  cursor: pointer;
  user-select: none;
  white-space: nowrap;
  transition: all var(--transition-fast);
}
.cat-chip:hover { border-color: var(--accent); color: var(--accent); }
.cat-chip.active { background: var(--accent); color: #fff; border-color: var(--accent); }

/* Filter bar - ChatGPT style inline chips */
.filter-bar {
  background: var(--bg-secondary);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  padding: var(--space-md);
  margin-bottom: var(--space-md);
}
.filter-group { margin-bottom: var(--space-sm); }
.filter-group:last-of-type { margin-bottom: var(--space-sm); }
.filter-label {
  display: block;
  font-size: 11px;
  font-weight: 600;
  color: var(--text-tertiary);
  text-transform: uppercase;
  letter-spacing: 0.3px;
  margin-bottom: 4px;
}
.filter-chips {
  display: flex;
  flex-wrap: wrap;
  gap: 4px;
}
.filter-chip {
  padding: 3px 10px;
  border-radius: var(--radius-full);
  font-size: 12px;
  color: var(--text-secondary);
  background: var(--bg-tertiary);
  cursor: pointer;
  user-select: none;
  border: 1px solid transparent;
  transition: all var(--transition-fast);
}
.filter-chip:hover { border-color: var(--border); }
.filter-chip.active { background: var(--accent); color: #fff; }
.filter-row-inline {
  display: flex;
  gap: var(--space-md);
  margin-top: 6px;
}
.cb-label {
  display: flex;
  align-items: center;
  gap: 4px;
  font-size: 12px;
  color: var(--text-secondary);
  cursor: pointer;
  user-select: none;
}
.cb-label input { accent-color: var(--accent); }

.results-info {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: var(--space-sm);
  font-size: 12px;
  color: var(--text-tertiary);
}
.clear-filters { color: var(--accent); cursor: pointer; }
.clear-filters:hover { opacity: 0.8; }

/* Grid */
.dish-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(240px, 1fr));
  gap: var(--space-md);
}

.empty-state {
  text-align: center;
  padding: 80px 20px;
  color: var(--text-tertiary);
}
.empty-icon { font-size: 48px; margin-bottom: 12px; opacity: 0.5; }
.empty-state p { margin-bottom: 8px; font-size: 14px; }
.empty-link { color: var(--accent); cursor: pointer; font-size: 13px; }

/* Detail dialog */
.detail-body { display: flex; flex-direction: column; gap: var(--space-md); }
.detail-img-wrap { border-radius: var(--radius-md); overflow: hidden; background: var(--bg-tertiary); }
.detail-img { width: 100%; max-height: 240px; object-fit: cover; }
.detail-tags { display: flex; flex-wrap: wrap; gap: 4px; margin-bottom: var(--space-sm); }
.detail-price { font-size: 26px; font-weight: 700; color: var(--text-primary); margin-bottom: 4px; }
.detail-desc { color: var(--text-secondary); font-size: 14px; line-height: 1.6; }
.detail-meta { display: flex; gap: var(--space-md); font-size: 12px; color: var(--text-tertiary); margin-top: var(--space-sm); }

.tag-warn { background: rgba(245, 158, 11, 0.12); color: #b45309; }
body.dark .tag-warn { color: #fbbf24; }

@media (max-width: 640px) {
  .home-page { padding: var(--space-sm) var(--space-sm) 90px; }
  .dish-grid { grid-template-columns: repeat(2, 1fr); gap: var(--space-sm); }
  .filter-bar { padding: var(--space-sm); }
}
</style>
