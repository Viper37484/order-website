<template>
  <div class="cat-mgr"><div class="head"><h2>分类管理</h2><el-button type="primary" size="small" @click="open(null)">添加</el-button></div>
    <el-table :data="cats" border stripe size="small"><el-table-column prop="id" label="ID" width="60"/><el-table-column prop="name" label="名称"/><el-table-column prop="sort_order" label="排序" width="80"/><el-table-column label="操作" width="130"><template #default="{row}"><el-button size="small" @click="open(row)">编辑</el-button><el-popconfirm title="确认删除？" @confirm="del(row.id)"><template #reference><el-button size="small" type="danger">删除</el-button></template></el-popconfirm></template></el-table-column></el-table>
    <el-dialog v-model="show" :title="eid?'编辑':'添加'" width="92%">
      <el-form :model="f" label-width="60px"><el-form-item label="名称"><el-input v-model="f.name"/></el-form-item><el-form-item label="排序"><el-input-number v-model="f.sort_order" :min="0"/></el-form-item></el-form>
      <template #footer><el-button @click="show=false">取消</el-button><el-button type="primary" @click="save" :loading="saving">保存</el-button></template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { getAdminCategories, createCategory, updateCategory, deleteCategory } from '@/api/admin'
const cats=ref([]), loading=ref(false), saving=ref(false), show=ref(false), eid=ref(null)
const f=reactive({name:'',sort_order:0})
async function load(){loading.value=true;try{const r=await getAdminCategories();cats.value=r.data}finally{loading.value=false}}
function open(c){if(c){eid.value=c.id;f.name=c.name;f.sort_order=c.sort_order}else{eid.value=null;f.name='';f.sort_order=0}show.value=true}
async function save(){if(!f.name){ElMessage.warning('请输入名称');return}saving.value=true;try{if(eid.value){await updateCategory(eid.value,{...f});ElMessage.success('更新成功')}else{await createCategory({...f});ElMessage.success('添加成功')}show.value=false;load()}finally{saving.value=false}}
async function del(id){await deleteCategory(id);ElMessage.success('已删除');load()}
onMounted(load)
</script>

<style scoped>.head{display:flex;justify-content:space-between;align-items:center;margin-bottom:12px}.head h2{font-size:18px;font-weight:600;margin:0}</style>
