<template>
  <div class="photo-gallery">
    <el-page-header @back="goBack" content="宝宝照片" />
    
    <div class="gallery-actions">
      <el-button type="primary" @click="goToUpload">上传照片</el-button>
      <span class="photo-count">共 {{ photos.length }} 张照片</span>
    </div>
    
    <div v-if="loading" class="loading">
      <el-skeleton :rows="6" animated />
    </div>
    
    <div v-else-if="photos.length > 0" class="photos-container">
      <el-row :gutter="20">
        <el-col
          v-for="photo in photos"
          :key="photo.id"
          :xs="24"
          :sm="12"
          :md="8"
          :lg="6"
        >
          <el-card class="photo-card" :body-style="{ padding: '0px' }">
            <el-image
              :src="getPhotoUrl(photo.file_path)"
              :preview-src-list="previewUrls"
              :initial-index="photos.indexOf(photo)"
              fit="cover"
              class="photo-image"
              @click="openPreview(photos.indexOf(photo))"
            >
              <template #error>
                <div class="image-error">
                  <el-icon><picture /></el-icon>
                  <span>加载失败</span>
                </div>
              </template>
            </el-image>
            <div class="photo-content">
              <div class="photo-header">
                <span class="photo-title">{{ photo.title || '照片' }}</span>
              </div>
              <div class="photo-date">{{ formatDate(photo.photo_date) }}</div>
              <div class="photo-description" v-if="photo.description">
                {{ photo.description }}
              </div>
              <div class="photo-actions">
                <el-button size="small" type="danger" @click="deletePhoto(photo)">删除</el-button>
              </div>
            </div>
          </el-card>
        </el-col>
      </el-row>
    </div>
    
    <el-empty v-else description="暂无照片">
      <el-button type="primary" @click="goToUpload">上传第一张照片</el-button>
    </el-empty>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getBabyPhotos, deleteBabyPhoto } from '@/services/api'

const router = useRouter()
const route = useRoute()
const babyId = parseInt(route.params.babyId as string)

const photos = ref<any[]>([])
const loading = ref(true)

const getPhotoUrl = (filePath: string) => {
  if (!filePath) return ''
  return 'http://localhost:8003/' + filePath.replace(/\\/g, '/')
}

const previewUrls = computed(() => {
  return photos.value.map(photo => getPhotoUrl(photo.file_path))
})

const openPreview = (_index: number) => {
  // 预览功能由 el-image 的 preview-src-list 自动处理
}

const formatDate = (dateString: string) => {
  if (!dateString) return ''
  const date = new Date(dateString)
  return date.toLocaleDateString('zh-CN')
}

const goBack = () => {
  router.go(-1)
}

const goToUpload = () => {
  router.push(`/photos/upload/${babyId}`)
}

const deletePhoto = async (photo: any) => {
  try {
    await ElMessageBox.confirm('确定要删除这张照片吗？此操作不可恢复。', '确认删除', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    
    await deleteBabyPhoto(photo.id)
    ElMessage.success('删除成功')
    photos.value = photos.value.filter(p => p.id !== photo.id)
  } catch (error: any) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败: ' + error.message)
    }
  }
}

const loadPhotos = async () => {
  try {
    loading.value = true
    photos.value = await getBabyPhotos(babyId)
  } catch (error: any) {
    ElMessage.error('获取照片失败: ' + error.message)
    photos.value = []
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  loadPhotos()
})
</script>

<style scoped>
.photo-gallery {
  padding: 20px;
  max-width: 1200px;
  margin: 0 auto;
}

.gallery-actions {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin: 20px 0;
}

.photo-count {
  color: #909399;
  font-size: 14px;
}

.loading {
  padding: 40px 0;
}

.photos-container {
  margin-top: 20px;
}

.photo-card {
  margin-bottom: 20px;
  cursor: pointer;
  transition: transform 0.2s, box-shadow 0.2s;
}

.photo-card:hover {
  transform: translateY(-3px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.photo-image {
  width: 100%;
  height: 200px;
  display: block;
}

.image-error {
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  height: 100%;
  color: #909399;
}

.image-error .el-icon {
  font-size: 40px;
  margin-bottom: 10px;
}

.photo-content {
  padding: 12px;
}

.photo-header {
  margin-bottom: 5px;
}

.photo-title {
  font-weight: bold;
  font-size: 14px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.photo-date {
  font-size: 12px;
  color: #909399;
  margin-bottom: 8px;
}

.photo-description {
  font-size: 13px;
  color: #606266;
  margin-bottom: 10px;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.photo-actions {
  display: flex;
  justify-content: flex-end;
}
</style>
