<template>
  <div class="chat-widget">
    <button class="chat-toggle" @click="toggleChat" :title="panelVisible?'关闭':'AI助手'">
      <span v-if="!panelVisible">💬</span>
      <span v-else>✕</span>
    </button>
    <transition name="chat-panel">
      <div class="chat-panel" v-if="panelVisible">
        <div class="chat-header">
          <span>AI 助手</span>
          <span class="clear-btn" v-if="messages.length" @click="handleClear">清空</span>
        </div>
        <div class="chat-body" ref="bodyRef">
          <div v-if="!messages.length" class="welcome">
            <p>你好，我是餐厅助手</p>
            <p class="tip">• 推荐菜品搭配</p><p class="tip">• 解答口味偏好</p><p class="tip">• 提供点餐建议</p>
          </div>
          <div v-for="(m,i) in messages" :key="i" class="msg" :class="m.role">
            <div class="msg-bubble" v-text="m.content"></div>
          </div>
          <div v-if="loading" class="msg assistant"><div class="msg-bubble typing"><span></span><span></span><span></span></div></div>
        </div>
        <div class="chat-footer">
          <input v-model="inputText" class="chat-input" placeholder="输入消息..." @keydown.enter="handleSend" :disabled="loading" />
          <button class="chat-send" @click="handleSend" :disabled="loading||!inputText.trim()">发送</button>
        </div>
      </div>
    </transition>
  </div>
</template>

<script setup>
import { ref, nextTick, onMounted } from 'vue'
import { sendChat, getChatHistory, clearChatHistory } from '@/api/chat'
const panelVisible = ref(false)
const messages = ref([])
const inputText = ref('')
const loading = ref(false)
const bodyRef = ref(null)
function toggleChat() { panelVisible.value=!panelVisible.value; if(panelVisible.value) nextTick(scrollBottom) }
async function handleSend() {
  const t=inputText.value.trim(); if(!t||loading.value) return
  messages.value.push({role:'user',content:t}); inputText.value=''; await nextTick(scrollBottom)
  loading.value=true; const am={role:'assistant',content:''}; messages.value.push(am); await nextTick(scrollBottom)
  try { const res=await sendChat({message:t,stream:false}); am.content=res.data.reply }
  catch { am.content='抱歉，AI服务暂不可用' }
  finally { loading.value=false; await nextTick(scrollBottom) }
}
async function handleClear() { try{await clearChatHistory()}catch{} messages.value=[] }
function scrollBottom() { if(bodyRef.value) bodyRef.value.scrollTop=bodyRef.value.scrollHeight }
onMounted(async ()=>{ try{const r=await getChatHistory();if(r.data?.length) messages.value=r.data}catch{} })
</script>

<style scoped>
.chat-widget { position: fixed; bottom: 16px; right: 16px; z-index: 9999; }
.chat-toggle {
  width: 44px; height: 44px; border-radius: 50%; border: none;
  background: var(--accent); color: #fff; font-size: 18px; cursor: pointer;
  box-shadow: var(--shadow-md); transition: transform var(--transition-fast);
  display: flex; align-items: center; justify-content: center;
}
.chat-toggle:active { transform: scale(0.94); }
.chat-panel { position: absolute; bottom: 54px; right: 0; width: 340px; height: 440px; background: var(--bg-secondary); border: 1px solid var(--border); border-radius: var(--radius-lg); box-shadow: var(--shadow-lg); display: flex; flex-direction: column; overflow: hidden; }
.chat-panel-enter-active { transition: all var(--transition-slow); }
.chat-panel-enter-from { opacity: 0; transform: translateY(12px) scale(0.96); }
.chat-header { padding: 10px 14px; font-size: 14px; font-weight: 600; border-bottom: 1px solid var(--border); display: flex; justify-content: space-between; align-items: center; flex-shrink: 0; }
.clear-btn { font-size: 11px; color: var(--text-tertiary); cursor: pointer; font-weight: 400; }
.chat-body { flex: 1; overflow-y: auto; padding: 10px; }
.welcome { text-align: center; padding: 24px 0; color: var(--text-tertiary); font-size: 13px; }
.tip { font-size: 12px; color: var(--text-tertiary); }
.msg { margin-bottom: 12px; display: flex; }
.msg.user { justify-content: flex-end; }
.msg-bubble { max-width: 80%; padding: 8px 12px; border-radius: var(--radius-md); font-size: 13px; line-height: 1.55; word-break: break-word; }
.msg.user .msg-bubble { background: var(--accent); color: #fff; }
.msg.assistant .msg-bubble { background: var(--bg-tertiary); color: var(--text-primary); }
.typing span { display: inline-block; width: 5px; height: 5px; border-radius: 50%; background: var(--text-tertiary); margin: 0 1px; animation: dot 1.4s infinite; }
.typing span:nth-child(2){animation-delay:0.2s}.typing span:nth-child(3){animation-delay:0.4s}
@keyframes dot { 0%,60%,100%{opacity:0.3;transform:translateY(0)} 30%{opacity:1;transform:translateY(-4px)} }
.chat-footer { display: flex; gap: 6px; padding: 8px 10px; border-top: 1px solid var(--border); flex-shrink: 0; }
.chat-input { flex: 1; border: 1px solid var(--border); border-radius: var(--radius-full); padding: 6px 14px; font-size: 13px; background: var(--bg-tertiary); color: var(--text-primary); outline: none; }
.chat-input:focus { border-color: var(--accent); }
.chat-send { padding: 6px 14px; border-radius: var(--radius-full); border: none; background: var(--accent); color: #fff; font-size: 12px; cursor: pointer; font-weight: 500; }
.chat-send:disabled { opacity: 0.4; cursor: not-allowed; }

@media (max-width: 640px) {
  .chat-widget { bottom: 10px; right: 8px; }
  .chat-toggle { width: 40px; height: 40px; font-size: 16px; }
  .chat-panel { width: calc(100vw - 16px); height: calc(100vh - 110px); right: -4px; }
}
</style>
