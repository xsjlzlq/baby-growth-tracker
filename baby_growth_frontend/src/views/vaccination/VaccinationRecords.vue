<template>
  <div class="vaccination-records">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>疫苗记录</span>
          <el-button @click="addNewVaccination" type="primary">添加记录</el-button>
        </div>
      </template>
      
      <el-table 
        :data="vaccinations" 
        style="width: 100%" 
        v-loading="loading"
      >
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="baby.name" label="宝宝" width="120" />
        <el-table-column prop="vaccine_name" label="疫苗名称" width="150" />
        <el-table-column prop="vaccine_date" label="接种日期" width="120">
          <template #default="{ row }">
            {{ formatDate(row.vaccine_date) }}
          </template>
        </el-table-column>
        <el-table-column prop="next_due_date" label="下次预约" width="120">
          <template #default="{ row }">
            {{ row.next_due_date ? formatDate(row.next_due_date) : '无' }}
          </template>
        </el-table-column>
        <el-table-column prop="notes" label="备注" />
        <el-table-column label="操作" width="150">
          <template #default="{ row }">
            <el-button size="small" @click="editVaccination(row)">编辑</el-button>
            <el-button size="small" type="danger" @click="deleteVaccination(row.id)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
      
      <el-pagination
        class="pagination"
        @size-change="handleSizeChange"
        @current-change="handleCurrentChange"
        :current-page="currentPage"
        :page-sizes="[10, 20, 50, 100]"
        :page-size="pageSize"
        layout="total, sizes, prev, pager, next, jumper"
        :total="total"
        v-if="total > pageSize"
      />
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getVaccinations, deleteVaccination as deleteVaccinationApi } from '@/services/api'
import { getBabies } from '@/services/api'

const router = useRouter()
const vaccinations = ref<any[]>([])
const loading = ref(false)
const currentPage = ref(1)
const pageSize = ref(10)
const total = ref(0)

const formatDate = (dateString: string) => {
  if (!dateString) return ''
  const date = new Date(dateString)
  return date.toLocaleDateString('zh-CN')
}

const loadVaccinations = async () => {
  loading.value = true
  try {
    const response = await getVaccinations(
      (currentPage.value - 1) * pageSize.value,
      pageSize.value
    )
    
    // 获取所有宝宝信息以便显示宝宝姓名
    const babiesResponse = await getBabies()
    const babiesMap: Record<number, any> = {}
    babiesResponse.forEach((baby: any) => {
      babiesMap[baby.id] = baby
    })
    
    // 将宝宝信息添加到每条记录中
    vaccinations.value = response.map((vaccination: any) => ({
      ...vaccination,
      baby: babiesMap[vaccination.baby_id] || { name: '未知宝宝' }
    }))
    
    // 获取总数
    // 注意：这里需要一个获取总数的API，如果后端没有提供，暂时使用假数据
    total.value = response.length > 0 ? response.length * 10 : 0 // 这里是临时方案
  } catch (error: any) {
    ElMessage.error('获取疫苗记录失败: ' + error.message)
  } finally {
    loading.value = false
  }
}

const addNewVaccination = () => {
  router.push('/vaccinations/add')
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

const handleSizeChange = (size: number) => {
  pageSize.value = size
  loadVaccinations()
}

const handleCurrentChange = (page: number) => {
  currentPage.value = page
  loadVaccinations()
}

onMounted(() => {
  loadVaccinations()
})
</script>

<style scoped>
.vaccination-records {
  padding: 20px;
  max-width: 1200px;
  margin: 0 auto;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.pagination {
  margin-top: 20px;
  text-align: right;
}
</style>