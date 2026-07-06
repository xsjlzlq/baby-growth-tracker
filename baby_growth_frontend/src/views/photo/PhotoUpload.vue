<template>
  <div class="photo-upload">
    <el-page-header @back="goBack" content="上传宝宝照片" />
    
    <el-card class="upload-card">
      <el-form :model="form" label-width="100px" style="max-width: 500px;">
        <el-form-item label="宝宝">
          <span>{{ babyName }}</span>
        </el-form-item>
        
        <el-form-item label="照片">
          <el-upload
            class="photo-uploader"
            action="#"
            :show-file-list="true"
            :file-list="fileList"
            :on-change="handleFileChange"
            :auto-upload="false"
            accept="image/*"
            list-type="picture"
            :limit="1"
          >
            <el-button type="primary">选择照片</el-button>
            <template #tip>
              <div class="el-upload__tip">支持 jpg/png 格式，单张不超过 10MB</div>
            </template>
          </el-upload>
        </el-form-item>
        
        <el-form-item label="照片标题">
          <el-input v-model="form.title" placeholder="请输入照片标题（选填）" maxlength="50" show-word-limit />
        </el-form-item>
        
        <el-form-item label="照片描述">
          <el-input
            v-model="form.description"
            type="textarea"
            :rows="3"
            placeholder="请输入照片描述（选填）"
            maxlength="200"
            show-word-limit
          />
        </el-form-item>
        
        <el-form-item label="拍摄日期">
          <el-date-picker
            v-model="form.photo_date"
            type="date"
            placeholder="请选择拍摄日期"
            format="YYYY-MM-DD"
            value-format="YYYY-MM-DD"
            :default-value="new Date()"
          />
        </el-form-item>
        
        <el-form-item>
          <el-button type="primary" @click="submitUpload" :loading="uploading" :disabled="!selectedFile">
            上传照片
          </el-button>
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
import { getBaby, uploadBabyPhoto } from '@/services/api'

const router = useRouter()
const route = useRoute()
const babyId = parseInt(route.params.babyId as string)

const babyName = ref('')
const uploading = ref(false)
const selectedFile = ref<File | null>(null)
const fileList = ref<any[]>([])

const form = reactive({
  title: '',
  description: '',
  photo_date: new Date().toISOString().split('T')[0] as string
})

const handleFileChange = (file: any) => {
  selectedFile.value = file.raw
  fileList.value = [file]
}

const submitUpload = async () => {
  if (!selectedFile.value) {
    ElMessage.warning('请先选择一张照片')
    return
  }
  
  uploading.value = true
  
  try {
    await uploadBabyPhoto(
      babyId,
      selectedFile.value,
      form.title || undefined,
      form.description || undefined,
      form.photo_date || undefined
    )
    ElMessage.success('照片上传成功')
    router.push(`/babies/${babyId}`)
  } catch (error: any) {
    const msg = error.message || (typeof error === 'object' ? JSON.stringify(error) : '未知错误')
    ElMessage.error(`上传失败: ${msg}`)
  } finally {
    uploading.value = false
  }
}

const goBack = () => {
  router.go(-1)
}

onMounted(async () => {
  try {
    const baby = await getBaby(babyId)
    babyName.value = baby.name
  } catch (error: any) {
    ElMessage.error('获取宝宝信息失败')
    router.push('/dashboard')
  }
})
</script>

<style scoped>
.photo-upload {
  padding: 20px;
  max-width: 600px;
  margin: 0 auto;
}

.upload-card {
  margin-top: 20px;
}

.photo-uploader {
  width: 100%;
}

.el-upload__tip {
  color: #999;
  font-size: 12px;
}
</style>
