<template>
  <div class="add-record">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>添加成长记录</span>
        </div>
      </template>
      
      <el-form 
        :model="form" 
        :rules="rules" 
        ref="formRef"
        label-width="100px"
        style="max-width: 500px;"
      >
        <el-form-item label="宝宝" prop="baby_id">
          <el-select v-model="form.baby_id" placeholder="请选择宝宝" style="width: 100%">
            <el-option
              v-for="baby in babies"
              :key="baby.id"
              :label="baby.name"
              :value="baby.id"
            />
          </el-select>
        </el-form-item>
        
        <el-form-item label="记录类型" prop="record_type">
          <el-select v-model="form.record_type" placeholder="请选择记录类型" style="width: 100%" @change="onTypeChange">
            <el-option label="身高" value="身高" />
            <el-option label="体重" value="体重" />
            <el-option label="里程碑" value="里程碑" />
            <el-option label="日记" value="日记" />
          </el-select>
        </el-form-item>
        
        <el-form-item v-if="showValueInput" label="数值" prop="value">
          <el-input v-model="form.value" :placeholder="`请输入${form.record_type}${unitLabel}`">
            <template #append>{{ form.unit }}</template>
          </el-input>
        </el-form-item>
        
        <el-form-item v-if="form.record_type !== '日记'" label="单位">
          <el-select v-model="form.unit" placeholder="请选择单位" style="width: 100%">
            <el-option label="厘米(cm)" value="cm" v-if="form.record_type === '身高'" />
            <el-option label="米(m)" value="m" v-if="form.record_type === '身高'" />
            <el-option label="千克(kg)" value="kg" v-if="form.record_type === '体重'" />
            <el-option label="克(g)" value="g" v-if="form.record_type === '体重'" />
          </el-select>
        </el-form-item>
        
        <el-form-item v-if="showNotesInput" label="备注" prop="notes">
          <el-input 
            v-model="form.notes" 
            type="textarea" 
            :placeholder="`请输入${form.record_type}备注`"
            :rows="3"
          />
        </el-form-item>
        
        <el-form-item label="记录日期" prop="record_date">
          <el-date-picker
            v-model="form.record_date"
            type="date"
            placeholder="请选择记录日期"
            format="YYYY-MM-DD"
            value-format="YYYY-MM-DD"
            style="width: 100%"
          />
        </el-form-item>
        
        <el-form-item>
          <el-button type="primary" @click="submitForm" :loading="submitting">提交</el-button>
          <el-button @click="goBack">返回</el-button>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted, computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { ElMessage } from 'element-plus'
import { getBabies, createGrowthRecord } from '@/services/api'

const router = useRouter()
const route = useRoute()
const formRef = ref()
const submitting = ref(false)

const form = reactive({
  baby_id: null as number | null,
  record_type: '',
  value: '',
  unit: '',
  notes: '',
  record_date: new Date().toISOString().split('T')[0]
})

const babies = ref<any[]>([])

const showValueInput = computed(() => {
  return ['身高', '体重'].includes(form.record_type)
})

const showNotesInput = computed(() => {
  return ['里程碑', '日记'].includes(form.record_type)
})

const unitLabel = computed(() => {
  if (form.record_type === '身高') return '(cm)'
  if (form.record_type === '体重') return '(kg)'
  return ''
})

const rules = {
  baby_id: [
    { required: true, message: '请选择宝宝', trigger: 'change' }
  ],
  record_type: [
    { required: true, message: '请选择记录类型', trigger: 'change' }
  ],
  value: [
    { required: true, message: '请输入数值', trigger: 'blur' },
    { pattern: /^\d+(\.\d+)?$/, message: '请输入有效的数值', trigger: 'blur' }
  ],
  record_date: [
    { required: true, message: '请选择记录日期', trigger: 'change' }
  ]
}

const onTypeChange = (val: string) => {
  if (val === '身高') {
    form.unit = 'cm'
  } else if (val === '体重') {
    form.unit = 'kg'
  } else {
    form.unit = ''
  }
}

const loadBabies = async () => {
  try {
    const response: any = await getBabies()
    // API响应拦截器已返回response.data，直接使用
    babies.value = response
  } catch (error: any) {
    ElMessage.error('获取宝宝列表失败: ' + error.message)
  }
}

const submitForm = async () => {
  if (!formRef.value) return
  
  // 如果是里程碑或日记，value字段设为空字符串
  if (['里程碑', '日记'].includes(form.record_type)) {
    form.value = ''
  }
  
  await formRef.value.validate((valid: boolean) => {
    if (valid) {
      submitting.value = true
      
      createGrowthRecord(form)
        .then(() => {
          ElMessage.success('成长记录添加成功')
          
          // 根据是否有babyId参数决定跳转
          const babyId: any = route.query.babyId
          if (babyId) {
            router.push(`/babies/${babyId}`)
          } else {
            router.push('/records/list')
          }
        })
        .catch(err => {
          ElMessage.error(`添加失败: ${err.message || '未知错误'}`)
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

onMounted(() => {
  loadBabies()
  
  // 如果URL中有babyId参数，则默认选中该宝宝
  const babyId: any = Number(route.query.babyId)
  if (babyId) {
    form.baby_id = babyId
  }
})
</script>

<style scoped>
.add-record {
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