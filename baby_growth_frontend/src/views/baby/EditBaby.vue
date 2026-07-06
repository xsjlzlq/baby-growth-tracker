<template>
  <div class="edit-baby">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>编辑宝宝信息</span>
        </div>
      </template>
      
      <el-form 
        :model="form" 
        :rules="rules" 
        ref="formRef"
        label-width="100px"
        style="max-width: 500px;"
        v-if="!loading"
      >
        <el-form-item label="宝宝姓名" prop="name">
          <el-input v-model="form.name" placeholder="请输入宝宝姓名" />
        </el-form-item>
        
        <el-form-item label="性别" prop="gender">
          <el-radio-group v-model="form.gender">
            <el-radio label="男">男</el-radio>
            <el-radio label="女">女</el-radio>
          </el-radio-group>
        </el-form-item>
        
        <el-form-item label="出生日期" prop="birth_date">
          <el-date-picker
            v-model="form.birth_date"
            type="date"
            placeholder="请选择出生日期"
            format="YYYY-MM-DD"
            value-format="YYYY-MM-DD"
          />
        </el-form-item>
        
        <el-form-item label="头像">
          <el-upload
            class="avatar-uploader"
            action="#"
            :show-file-list="false"
            :on-change="handleAvatarChange"
            :auto-upload="false"
            accept="image/*"
          >
            <img v-if="imageUrl" :src="imageUrl" class="avatar" />
            <el-icon v-else class="avatar-uploader-icon">
              <Plus />
            </el-icon>
          </el-upload>
        </el-form-item>

        <el-divider content-position="left">出生信息</el-divider>

        <el-form-item label="血型">
          <el-select v-model="form.blood_type" placeholder="请选择血型" clearable>
            <el-option label="A型" value="A" />
            <el-option label="B型" value="B" />
            <el-option label="AB型" value="AB" />
            <el-option label="O型" value="O" />
          </el-select>
        </el-form-item>

        <el-form-item label="出生身高(cm)">
          <el-input-number v-model="form.birth_height" :min="30" :max="70" placeholder="请输入出生身高" />
        </el-form-item>

        <el-form-item label="出生体重(g)">
          <el-input-number v-model="form.birth_weight" :min="1000" :max="6000" placeholder="请输入出生体重" />
        </el-form-item>

        <el-divider content-position="left">健康信息</el-divider>

        <el-form-item label="过敏信息">
          <el-input
            v-model="form.allergy_info"
            type="textarea"
            :rows="3"
            placeholder="请填写过敏信息，如：无 / 牛奶过敏"
          />
        </el-form-item>

        <el-form-item label="备注">
          <el-input
            v-model="form.notes"
            type="textarea"
            :rows="3"
            placeholder="其他需要备注的信息"
          />
        </el-form-item>
        
        <el-form-item>
          <el-button type="primary" @click="submitForm" :loading="submitting">保存</el-button>
          <el-button @click="goBack">返回</el-button>
        </el-form-item>
      </el-form>
      
      <div v-else class="loading">
        <el-skeleton :rows="6" animated />
      </div>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { ElMessage } from 'element-plus'
import { Plus } from '@element-plus/icons-vue'
import { getBaby, updateBaby } from '@/services/api'

const router = useRouter()
const route = useRoute()
const babyId = parseInt(route.params.id as string)

const formRef = ref()
const submitting = ref(false)
const loading = ref(true)
const imageUrl = ref('')

const form = reactive({
  name: '',
  gender: '男',
  birth_date: '',
  avatar: '',
  blood_type: '',
  birth_height: undefined as number | undefined,
  birth_weight: undefined as number | undefined,
  allergy_info: '',
  notes: ''
})

const rules = {
  name: [
    { required: true, message: '请输入宝宝姓名', trigger: 'blur' },
    { min: 1, max: 20, message: '长度在1到20个字符之间', trigger: 'blur' }
  ],
  gender: [
    { required: true, message: '请选择性别', trigger: 'change' }
  ],
  birth_date: [
    { required: true, message: '请选择出生日期', trigger: 'change' }
  ]
}

const handleAvatarChange = (file: any) => {
  const reader = new FileReader()
  reader.onload = (e) => {
    imageUrl.value = e.target?.result as string
    form.avatar = e.target?.result as string
  }
  reader.readAsDataURL(file.raw)
}

const loadBaby = async () => {
  try {
    loading.value = true
    const baby = await getBaby(babyId)
    form.name = baby.name
    form.gender = baby.gender
    form.birth_date = baby.birth_date
    form.avatar = baby.avatar || ''
    form.blood_type = baby.blood_type || ''
    form.birth_height = baby.birth_height
    form.birth_weight = baby.birth_weight
    form.allergy_info = baby.allergy_info || ''
    form.notes = baby.notes || ''
    imageUrl.value = baby.avatar || ''
  } catch (error: any) {
    ElMessage.error('获取宝宝信息失败: ' + error.message)
    router.push('/dashboard')
  } finally {
    loading.value = false
  }
}

const submitForm = async () => {
  if (!formRef.value) return
  
  await formRef.value.validate((valid: boolean) => {
    if (valid) {
      submitting.value = true
      
      updateBaby(babyId, form)
        .then(() => {
          ElMessage.success('宝宝信息更新成功')
          router.push(`/babies/${babyId}`)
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

onMounted(() => {
  loadBaby()
})
</script>

<style scoped>
.edit-baby {
  padding: 20px;
  max-width: 800px;
  margin: 0 auto;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.loading {
  padding: 20px;
}

.avatar-uploader {
  border: 1px dashed var(--el-border-color);
  border-radius: 6px;
  cursor: pointer;
  position: relative;
  overflow: hidden;
  transition: var(--el-transition-duration-fast);
}

.avatar-uploader:hover {
  border-color: var(--el-color-primary);
}

.avatar-uploader-icon {
  font-size: 28px;
  color: #8c939d;
  width: 178px;
  height: 178px;
  text-align: center;
}

.avatar {
  width: 178px;
  height: 178px;
  display: block;
}
</style>
