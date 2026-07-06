<template>
  <div class="edit-vaccination">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>编辑疫苗记录</span>
        </div>
      </template>
      
      <el-form 
        :model="form" 
        :rules="rules" 
        ref="formRef"
        label-width="120px"
        style="max-width: 500px;"
      >
        <el-form-item label="宝宝" prop="baby_id">
          <el-select v-model="form.baby_id" placeholder="请选择宝宝" style="width: 100%" disabled>
            <el-option
              v-for="baby in babies"
              :key="baby.id"
              :label="baby.name"
              :value="baby.id"
            />
          </el-select>
        </el-form-item>
        
        <el-form-item label="疫苗名称" prop="vaccine_name">
          <el-input v-model="form.vaccine_name" placeholder="请输入疫苗名称" />
        </el-form-item>
        
        <el-form-item label="接种日期" prop="vaccine_date">
          <el-date-picker
            v-model="form.vaccine_date"
            type="date"
            placeholder="请选择接种日期"
            format="YYYY-MM-DD"
            value-format="YYYY-MM-DD"
            style="width: 100%"
          />
        </el-form-item>
        
        <el-form-item label="下次预约日期">
          <el-date-picker
            v-model="form.next_due_date"
            type="date"
            placeholder="请选择下次预约日期"
            format="YYYY-MM-DD"
            value-format="YYYY-MM-DD"
            style="width: 100%"
          />
        </el-form-item>
        
        <el-form-item label="备注">
          <el-input 
            v-model="form.notes" 
            type="textarea" 
            :rows="4"
            placeholder="请输入备注信息"
          />
        </el-form-item>
        
        <el-form-item>
          <el-button type="primary" @click="submitForm" :loading="submitting">更新</el-button>
          <el-button @click="goBack">返回</el-button>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { ElMessage } from 'element-plus'
import { getBabies, getVaccination, updateVaccination } from '@/services/api'

const router = useRouter()
const route = useRoute()
const formRef = ref()
const submitting = ref(false)

const form = reactive({
  id: 0,
  baby_id: 0,
  vaccine_name: '',
  vaccine_date: '',
  next_due_date: '',
  notes: ''
})

const babies = ref<any[]>([])

const rules = {
  baby_id: [
    { required: true, message: '请选择宝宝', trigger: 'change' }
  ],
  vaccine_name: [
    { required: true, message: '请输入疫苗名称', trigger: 'blur' },
    { min: 1, max: 50, message: '长度在1到50个字符之间', trigger: 'blur' }
  ],
  vaccine_date: [
    { required: true, message: '请选择接种日期', trigger: 'change' }
  ]
}

const loadBabies = async () => {
  try {
    const response = await getBabies()
    babies.value = response
  } catch (error: any) {
    ElMessage.error('获取宝宝列表失败: ' + error.message)
  }
}

const loadVaccination = async () => {
  try {
    const response = await getVaccination(Number(route.params.id))
    Object.assign(form, response)
  } catch (error: any) {
    ElMessage.error('获取疫苗记录失败: ' + error.message)
  }
}

const submitForm = async () => {
  if (!formRef.value) return
  
  await formRef.value.validate((valid: boolean) => {
    if (valid) {
      submitting.value = true
      
      updateVaccination(form.id, form)
        .then(() => {
          ElMessage.success('疫苗记录更新成功')
          
          // 返回到宝宝详情页面
          router.push(`/babies/${form.baby_id}`)
        })
        .catch(err => {
          ElMessage.error(`更新失败: ${err.message || '未知错误'}`)
        })
        .finally(() => {
          submitting.value = false
        })
    } else {
      ElMessage.error('请填写必填项')
    }
  })
}

const goBack = () => {
  router.go(-1)
}

onMounted(async () => {
  await loadBabies()
  await loadVaccination()
})
</script>

<style scoped>
.edit-vaccination {
  padding: 20px;
  max-width: 800px;
  margin: 0 auto;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>