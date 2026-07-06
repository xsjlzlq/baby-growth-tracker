<template>
  <div class="baby-profile-container">
    <el-page-header @back="goBack" content="宝宝档案" />
    
    <div v-if="baby" class="profile-content">
      <el-card class="baby-card">
        <div class="baby-header">
          <div class="avatar-section">
            <el-avatar :size="100" :src="baby.avatar || defaultAvatar">
              <img :src="defaultAvatar" alt="默认头像" />
            </el-avatar>
          </div>
            <div class="info-section">
            <h2>{{ baby.name }}</h2>
            <div class="info-row">
              <span class="gender">{{ baby.gender === '男' ? '👦' : '👧' }} {{ baby.gender }}</span>
              <span class="age">{{ baby.age_display }}</span>
            </div>
            <div class="info-row">
              <span>出生日期: {{ formatDate(baby.birth_date) }}</span>
            </div>
            <div class="info-row" v-if="baby.blood_type || baby.birth_height || baby.birth_weight">
              <span v-if="baby.blood_type">血型: {{ baby.blood_type }}型</span>
              <span v-if="baby.birth_height">出生身高: {{ baby.birth_height }}cm</span>
              <span v-if="baby.birth_weight">出生体重: {{ baby.birth_weight }}g</span>
            </div>
            <div class="info-row" v-if="baby.allergy_info">
              <span class="allergy-info">过敏信息: {{ baby.allergy_info }}</span>
            </div>
          </div>
        </div>
        
        <div class="actions">
          <el-button type="primary" @click="showGrowthReport">查看成长报告</el-button>
          <el-button @click="editBaby">编辑宝宝信息</el-button>
          <el-button @click="goToPhotos">宝宝照片</el-button>
        </div>
      </el-card>
      
      <el-tabs class="profile-tabs">
        <el-tab-pane label="成长记录" name="growth">
          <div class="records-list">
            <el-table :data="growthRecords" style="width: 100%">
              <el-table-column prop="record_type" label="类型" width="120"></el-table-column>
              <el-table-column prop="value" label="数值" width="120">
                <template #default="{ row }">
                  {{ row.value || '-' }}
                  <span v-if="row.value">{{ row.unit }}</span>
                </template>
              </el-table-column>
              <el-table-column prop="record_date" label="记录日期">
                <template #default="{ row }">
                  {{ formatDate(row.record_date) }}
                </template>
              </el-table-column>
              <el-table-column prop="notes" label="备注"></el-table-column>
              <el-table-column label="操作" width="150">
                <template #default="{ row }">
                  <el-button size="small" @click="editRecord(row)">编辑</el-button>
                  <el-button size="small" type="danger" @click="deleteRecord(row.id)">删除</el-button>
                </template>
              </el-table-column>
            </el-table>
            <el-button @click="addNewRecord" style="margin-top: 20px;">添加新记录</el-button>
          </div>
        </el-tab-pane>
        
        <el-tab-pane label="疫苗记录" name="vaccines">
          <div class="vaccines-list">
            <el-table :data="vaccinations" style="width: 100%">
              <el-table-column prop="vaccine_name" label="疫苗名称" width="150"></el-table-column>
              <el-table-column prop="vaccine_date" label="接种日期">
                <template #default="{ row }">
                  {{ formatDate(row.vaccine_date) }}
                </template>
              </el-table-column>
              <el-table-column prop="next_due_date" label="下次预约">
                <template #default="{ row }">
                  {{ row.next_due_date ? formatDate(row.next_due_date) : '无' }}
                </template>
              </el-table-column>
              <el-table-column prop="notes" label="备注"></el-table-column>
              <el-table-column label="操作" width="150">
                <template #default="{ row }">
                  <el-button size="small" @click="editVaccination(row)">编辑</el-button>
                  <el-button size="small" type="danger" @click="deleteVaccination(row.id)">删除</el-button>
                </template>
              </el-table-column>
            </el-table>
            <el-button @click="addNewVaccination" style="margin-top: 20px;">添加疫苗记录</el-button>
          </div>
        </el-tab-pane>

        <el-tab-pane label="生活照片" name="photos">
          <div class="photos-section">
            <div class="photos-header">
              <el-button type="primary" @click="goToUploadPhoto">上传照片</el-button>
            </div>
            <div class="photos-grid" v-if="photos.length > 0">
              <el-card
                v-for="photo in photos"
                :key="photo.id"
                class="photo-card"
                :body-style="{ padding: '0px' }"
              >
                <el-image
                  :src="getPhotoUrl(photo.file_path)"
                  :preview-src-list="[getPhotoUrl(photo.file_path)]"
                  fit="cover"
                  class="photo-image"
                />
                <div class="photo-info">
                  <div class="photo-title">{{ photo.title || '照片' }}</div>
                  <div class="photo-date">{{ formatDate(photo.photo_date) }}</div>
                  <el-button size="small" type="danger" @click="deletePhoto(photo.id)">删除</el-button>
                </div>
              </el-card>
            </div>
            <el-empty v-else description="暂无照片" />
          </div>
        </el-tab-pane>
      </el-tabs>
    </div>
    
    <div v-else class="loading">
      <el-skeleton :rows="6" animated />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getBaby } from '@/services/api'
import { getGrowthRecords, deleteGrowthRecord } from '@/services/api'
import { getVaccinations, deleteVaccination as deleteVaccinationApi } from '@/services/api'
import { getBabyPhotos, deleteBabyPhoto } from '@/services/api'

const router = useRouter()
const route = useRoute()
const babyId = parseInt(route.params.id as string)

const baby = ref<any>(null)
const growthRecords = ref<any[]>([])
const vaccinations = ref<any[]>([])
const photos = ref<any[]>([])

const defaultAvatar = 'https://cube.elemecdn.com/0/88/03b0d39583f48206768a7534e55bcpng.png'

const goBack = () => {
  router.go(-1)
}

const showGrowthReport = () => {
  router.push(`/records/report/${babyId}`)
}

const formatDate = (dateString: string) => {
  if (!dateString) return ''
  const date = new Date(dateString)
  return date.toLocaleDateString('zh-CN')
}

const editBaby = () => {
  router.push(`/babies/edit/${babyId}`)
}

const goToPhotos = () => {
  router.push(`/photos/${babyId}`)
}

const goToUploadPhoto = () => {
  router.push(`/photos/upload/${babyId}`)
}

const getPhotoUrl = (filePath: string) => {
  if (!filePath) return ''
  return 'http://localhost:8003/' + filePath.replace(/\\/g, '/')
}

const deletePhoto = async (id: number) => {
  try {
    await ElMessageBox.confirm('确定要删除这张照片吗?', '确认删除', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    
    await deleteBabyPhoto(id)
    ElMessage.success('删除成功')
    loadPhotos()
  } catch (error) {
    console.log('取消删除')
  }
}

const addNewRecord = () => {
  router.push(`/records/add?babyId=${babyId}`)
}

const editRecord = (record: any) => {
  router.push(`/records/edit/${record.id}`)
}

const deleteRecord = async (id: number) => {
  try {
    await ElMessageBox.confirm('确定要删除这条记录吗?', '确认删除', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    
    await deleteGrowthRecord(id)
    ElMessage.success('删除成功')
    loadGrowthRecords()
  } catch (error) {
    console.log('取消删除')
  }
}

const addNewVaccination = () => {
  router.push(`/vaccinations/add?babyId=${babyId}`)
}

const editVaccination = (vaccination: any) => {
  router.push(`/vaccinations/edit/${vaccination.id}`)
}

const deleteVaccination = async (id: number) => {
  try {
    await ElMessageBox.confirm('确定要删除这条疫苗记录吗?', '确认删除', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    
    await deleteVaccinationApi(id)
    ElMessage.success('删除成功')
    loadVaccinations()
  } catch (error) {
    console.log('取消删除')
  }
}

const loadBaby = async () => {
  try {
    const response = await getBaby(babyId)
    baby.value = response
  } catch (error: any) {
    ElMessage.error('获取宝宝信息失败: ' + error.message)
  }
}

const loadGrowthRecords = async () => {
  try {
    const response = await getGrowthRecords()
    growthRecords.value = response.filter((r: any) => r.baby_id === babyId)
  } catch (error: any) {
    ElMessage.error('获取成长记录失败: ' + error.message)
  }
}

const loadVaccinations = async () => {
  try {
    const response = await getVaccinations()
    vaccinations.value = response.filter((v: any) => v.baby_id === babyId)
  } catch (error: any) {
    ElMessage.error('获取疫苗记录失败: ' + error.message)
  }
}

const loadPhotos = async () => {
  try {
    const response = await getBabyPhotos(babyId)
    photos.value = response
  } catch (error: any) {
    console.error('获取照片失败:', error)
    photos.value = []
  }
}

onMounted(() => {
  loadBaby()
  loadGrowthRecords()
  loadVaccinations()
  loadPhotos()
})
</script>

<style scoped>
.baby-profile-container {
  padding: 20px;
  max-width: 1000px;
  margin: 0 auto;
}

.profile-content {
  margin-top: 20px;
}

.baby-card {
  margin-bottom: 20px;
}

.baby-header {
  display: flex;
  align-items: center;
  margin-bottom: 20px;
}

.avatar-section {
  margin-right: 20px;
}

.info-section h2 {
  margin: 0 0 10px 0;
}

.info-row {
  display: flex;
  gap: 20px;
  margin-bottom: 5px;
}

.gender, .age {
  font-size: 16px;
  font-weight: bold;
}

.actions {
  display: flex;
  gap: 10px;
  margin-bottom: 20px;
}

.profile-tabs {
  margin-top: 20px;
}

.records-list, .vaccines-list {
  padding: 20px 0;
}

.loading {
  margin-top: 20px;
}

.allergy-info {
  color: #e6a23c;
  font-weight: bold;
}

.photos-section {
  padding: 20px 0;
}

.photos-header {
  margin-bottom: 20px;
}

.photos-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
  gap: 20px;
}

.photo-card {
  cursor: pointer;
  transition: transform 0.2s;
}

.photo-card:hover {
  transform: translateY(-5px);
}

.photo-image {
  width: 100%;
  height: 150px;
  display: block;
}

.photo-info {
  padding: 10px;
}

.photo-title {
  font-weight: bold;
  margin-bottom: 5px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.photo-date {
  font-size: 12px;
  color: #999;
  margin-bottom: 10px;
}
</style>