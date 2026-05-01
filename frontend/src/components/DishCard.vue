<template>
  <div class="dish-card" @click="$emit('click')">
    <div class="dish-image">
      <div v-if="!dish.image" class="dish-img-placeholder">
        <span>🍽️</span>
      </div>
      <img v-else :src="dish.image" :alt="dish.name" loading="lazy" />
    </div>
    <div class="dish-body">
      <div class="dish-tags">
        <span class="tag" v-if="dish.cuisine">{{ dish.cuisine }}</span>
        <span class="tag tag-accent" v-if="dish.calories === '低热量'">低卡</span>
        <span class="tag" v-if="dish.spiciness > 0">{{ ['','微辣','中辣','辣','变态辣'][dish.spiciness] }}</span>
        <span class="tag" v-if="dish.is_vegetarian">🥬</span>
      </div>
      <h3 class="dish-name">{{ dish.name }}</h3>
      <p class="dish-desc" v-if="dish.description">{{ dish.description }}</p>
      <div class="dish-footer">
        <span class="dish-price">&yen;{{ dish.price }}</span>
        <button class="add-btn" @click.stop="$emit('add', dish)">+</button>
      </div>
    </div>
  </div>
</template>

<script setup>
defineProps({ dish: { type: Object, required: true } })
defineEmits(['click', 'add'])
</script>

<style scoped>
.dish-card {
  background: var(--bg-secondary);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  overflow: hidden;
  cursor: pointer;
  transition: border-color var(--transition-fast), box-shadow var(--transition-fast);
}
.dish-card:hover { border-color: var(--accent); box-shadow: var(--shadow-sm); }
.dish-card:active { transform: scale(0.995); }

.dish-image {
  width: 100%;
  aspect-ratio: 4 / 3;
  overflow: hidden;
  background: var(--bg-tertiary);
}
.dish-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.3s ease;
}
.dish-card:hover .dish-image img { transform: scale(1.04); }
.dish-img-placeholder {
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 36px;
  opacity: 0.3;
}

.dish-body {
  padding: var(--space-sm) var(--space-sm) var(--space-md);
}
.dish-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 3px;
  margin-bottom: 6px;
}
.dish-name {
  font-size: 14px;
  font-weight: 600;
  color: var(--text-primary);
  margin-bottom: 2px;
  line-height: 1.4;
}
.dish-desc {
  font-size: 12px;
  color: var(--text-tertiary);
  margin-bottom: var(--space-sm);
  line-height: 1.4;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
.dish-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.dish-price {
  font-size: 17px;
  font-weight: 700;
  color: var(--text-primary);
}
.dish-price::before {
  content: '¥';
  font-size: 11px;
  font-weight: 500;
  color: var(--text-tertiary);
  margin-right: 1px;
}
.dish-price { font-size: 17px; } /* override to hide the yuan sign from data */

.add-btn {
  width: 30px;
  height: 30px;
  border-radius: var(--radius-sm);
  border: 1px solid var(--border);
  background: var(--bg-secondary);
  color: var(--accent);
  font-size: 18px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all var(--transition-fast);
  line-height: 1;
}
.add-btn:hover {
  background: var(--accent);
  color: #fff;
  border-color: var(--accent);
}

@media (max-width: 640px) {
  .dish-image { aspect-ratio: 1; }
  .dish-body { padding: 6px 8px 10px; }
  .dish-name { font-size: 13px; }
  .dish-price { font-size: 15px; }
}
</style>
