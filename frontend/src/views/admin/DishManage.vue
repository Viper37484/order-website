<template>
  <div class="dish-manage">
    <div class="page-head">
      <h2>菜品管理</h2>
      <el-button type="primary" @click="openDialog(null)">添加菜品</el-button>
    </div>

    <div class="table-wrap">
      <el-table :data="dishes" v-loading="loading" border stripe size="small" max-height="620">
        <el-table-column prop="id" label="ID" width="45" />
        <el-table-column prop="name" label="名称" min-width="100" />
        <el-table-column label="图片" width="65">
          <template #default="{row}"><img :src="row.image||'#'" class="thumb" /></template>
        </el-table-column>
        <el-table-column label="价格" width="80"><template #default="{row}">&yen;{{row.price.toFixed(2)}}</template></el-table-column>
        <el-table-column prop="category_name" label="分类" width="75" />
        <el-table-column label="菜系" width="65"><template #default="{row}"><span class="tag tag-sm" v-if="row.cuisine">{{row.cuisine}}</span></template></el-table-column>
        <el-table-column label="口味" width="110"><template #default="{row}"><span class="tag tag-sm" v-for="t in row.taste" :key="t" style="margin-right:2px">{{t}}</span></template></el-table-column>
        <el-table-column label="热度" width="60"><template #default="{row}"><span class="tag tag-sm tag-accent" v-if="row.calories==='低热量'">低卡</span><span class="tag tag-sm" v-else>{{row.calories||'中'}}</span></template></el-table-column>
        <el-table-column label="辣" width="50"><template #default="{row}">{{ ['-','微','中','辣','超'][row.spiciness]||'-' }}</template></el-table-column>
        <el-table-column label="状态" width="60"><template #default="{row}"><span class="tag tag-sm" :class="row.is_available?'tag-accent':''">{{row.is_available?'在售':'下架'}}</span></template></el-table-column>
        <el-table-column label="操作" width="130" fixed="right">
          <template #default="{row}">
            <el-button size="small" @click="openDialog(row)">编辑</el-button>
            <el-popconfirm title="确认删除？" @confirm="handleDelete(row.id)">
              <template #reference><el-button size="small" type="danger">删除</el-button></template>
            </el-popconfirm>
          </template>
        </el-table-column>
      </el-table>
    </div>

    <el-pagination v-if="total>pageSize" v-model:current-page="page" :page-size="pageSize" :total="total" layout="prev,pager,next" @current-change="loadDishes" small style="margin-top:12px;justify-content:center" />

    <el-dialog v-model="dialogVisible" :title="editingId?'编辑菜品':'添加菜品'" width="520px" top="3vh">
      <el-form :model="form" label-width="65px" size="default">
        <el-form-item label="名称"><el-input v-model="form.name" placeholder="菜品名称" /></el-form-item>
        <el-row :gutter="12">
          <el-col :span="12">
            <el-form-item label="分类">
              <el-select v-model="form.category_id" placeholder="选择" style="width:100%">
                <el-option v-for="c in categories" :key="c.id" :label="c.name" :value="c.id" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="价格"><el-input-number v-model="form.price" :min="0" :precision="2" style="width:100%" /></el-form-item>
          </el-col>
        </el-row>

        <el-form-item label="图片">
          <div class="upload-section">
            <div class="upload-preview" v-if="form.image">
              <img :src="form.image" class="preview-img" />
              <span class="preview-del" @click="form.image=''">✕</span>
            </div>
            <el-upload v-else :show-file-list="false" :before-upload="beforeUpload" :http-request="handleUpload" accept="image/*" :disabled="uploading">
              <div class="upload-box">
                <span class="upload-plus" v-if="!uploading">+</span>
                <span v-else>上传中...</span>
              </div>
            </el-upload>
          </div>
        </el-form-item>

        <el-form-item label="描述"><el-input v-model="form.description" type="textarea" :rows="2" placeholder="菜品描述" /></el-form-item>

        <el-row :gutter="12">
          <el-col :span="12">
            <el-form-item label="菜系">
              <el-select v-model="form.cuisine" placeholder="选择" style="width:100%" clearable>
                <el-option v-for="c in cuisineOpts" :key="c" :label="c" :value="c" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="做法">
              <el-select v-model="form.cooking_method" placeholder="选择" style="width:100%" clearable>
                <el-option v-for="m in methodOpts" :key="m" :label="m" :value="m" />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>

        <el-form-item label="口味">
          <el-checkbox-group v-model="form.taste">
            <el-checkbox v-for="t in tasteOpts" :key="t" :label="t" :value="t" />
          </el-checkbox-group>
        </el-form-item>

        <el-row :gutter="12">
          <el-col :span="12">
            <el-form-item label="热量">
              <el-radio-group v-model="form.calories" size="small">
                <el-radio value="低热量">低卡</el-radio>
                <el-radio value="中等">中等</el-radio>
                <el-radio value="高热量">高卡</el-radio>
              </el-radio-group>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="辣度">
              <el-rate v-model="form.spiciness" :max="4" show-score :texts="['不辣','微辣','中辣','辣','变态辣']" />
            </el-form-item>
          </el-col>
        </el-row>

        <el-form-item label="标签">
          <el-checkbox v-model="form.is_vegetarian">素食</el-checkbox>
          <el-checkbox v-model="form.is_recommended">推荐</el-checkbox>
          <el-checkbox v-model="form.is_available">在售</el-checkbox>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible=false">取消</el-button>
        <el-button type="primary" @click="handleSave" :loading="saving">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { getAllDishes, createDish, updateDish, deleteDish, uploadFile } from '@/api/admin'
import { getCategories } from '@/api/menu'

const dishes = ref([])
const categories = ref([])
const loading = ref(false)
const saving = ref(false)
const uploading = ref(false)
const dialogVisible = ref(false)
const editingId = ref(null)
const page = ref(1)
const pageSize = ref(20)
const total = ref(0)

const tasteOpts = ['甜','咸','酸','辣','苦','清淡','鲜']
const cuisineOpts = ['川菜','粤菜','鲁菜','苏菜','浙菜','闽菜','湘菜','徽菜','西餐','日料','韩料','东南亚','其他']
const methodOpts = ['炒','煮','蒸','烤','炸','炖','凉拌','其他']

const form = reactive({
  name:'', category_id:null, price:0, image:'', description:'',
  taste:[], cuisine:'', calories:'中等', spiciness:0,
  cooking_method:'', is_vegetarian:false, is_recommended:false, is_available:true
})

async function loadDishes() {
  loading.value=true
  try { const r=await getAllDishes({page:page.value,page_size:pageSize.value}); dishes.value=r.data.list; total.value=r.data.total }
  finally { loading.value=false }
}

function openDialog(dish) {
  if(dish) {
    editingId.value=dish.id
    form.name=dish.name; form.category_id=dish.category_id; form.price=dish.price
    form.image=dish.image||''; form.description=dish.description||''
    form.taste=[...dish.taste]; form.cuisine=dish.cuisine; form.calories=dish.calories||'中等'
    form.spiciness=dish.spiciness||0; form.cooking_method=dish.cooking_method
    form.is_vegetarian=!!dish.is_vegetarian; form.is_recommended=!!dish.is_recommended; form.is_available=!!dish.is_available
  } else {
    editingId.value=null
    Object.assign(form, {name:'',category_id:null,price:0,image:'',description:'',taste:[],cuisine:'',calories:'中等',spiciness:0,cooking_method:'',is_vegetarian:false,is_recommended:false,is_available:true})
  }
  dialogVisible.value=true
}

function beforeUpload(file) {
  if(!file.type.startsWith('image/')){ElMessage.error('仅支持图片');return false}
  if(file.size/1024/1024>5){ElMessage.error('不能超过5MB');return false}
  return true
}

async function handleUpload({file}) {
  uploading.value=true
  try { const r=await uploadFile(file); form.image=r.data.url; ElMessage.success('上传成功') }
  finally { uploading.value=false }
}

async function handleSave() {
  if(!form.name||!form.category_id){ElMessage.warning('请填写名称和分类');return}
  saving.value=true
  try {
    const data = {...form}
    if(editingId.value) { await updateDish(editingId.value, data); ElMessage.success('更新成功') }
    else { await createDish(data); ElMessage.success('添加成功') }
    dialogVisible.value=false; loadDishes()
  } finally { saving.value=false }
}

async function handleDelete(id) { await deleteDish(id); ElMessage.success('已删除'); loadDishes() }

onMounted(async ()=>{ const r=await getCategories(); categories.value=r.data; loadDishes() })
</script>

<style scoped>
.page-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px; }
.page-head h2 { font-size: 18px; font-weight: 600; margin: 0; }
.table-wrap { overflow-x: auto; background: var(--bg-secondary); border: 1px solid var(--border); border-radius: var(--radius-md); }
.thumb { width: 40px; height: 40px; object-fit: cover; border-radius: 4px; background: var(--bg-tertiary); }
.upload-section { display: flex; align-items: center; }
.upload-preview { position: relative; display: inline-block; }
.preview-img { width: 90px; height: 90px; object-fit: cover; border-radius: var(--radius-sm); border: 1px solid var(--border); }
.preview-del { position: absolute; top: -6px; right: -6px; width: 18px; height: 18px; background: var(--danger); color: #fff; border-radius: 50%; display: flex; align-items: center; justify-content: center; cursor: pointer; font-size: 10px; }
.upload-box { width: 90px; height: 90px; border: 2px dashed var(--border); border-radius: var(--radius-sm); display: flex; align-items: center; justify-content: center; cursor: pointer; color: var(--text-tertiary); font-size: 24px; transition: border-color var(--transition-fast); }
.upload-box:hover { border-color: var(--accent); color: var(--accent); }
</style>
