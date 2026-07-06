import fs from 'node:fs/promises'
import { createRequire } from 'node:module'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const __filename = fileURLToPath(import.meta.url)
const __dirname = path.dirname(__filename)
const repoRoot = path.resolve(__dirname, '..')
const require = createRequire(import.meta.url)
const { chromium, request } = require(path.join(repoRoot, 'baby_growth_frontend', 'node_modules', 'playwright'))

const frontendBaseUrl = process.env.FRONTEND_BASE_URL ?? 'http://127.0.0.1:8080'
const backendBaseUrlRaw = process.env.BACKEND_BASE_URL ?? 'http://127.0.0.1:8003/api/v1/'
const backendBaseUrl = backendBaseUrlRaw.endsWith('/') ? backendBaseUrlRaw : `${backendBaseUrlRaw}/`
const outputDir = path.join(repoRoot, 'copyright-materials', 'images')
const uploadImageCandidates = [
  path.join(repoRoot, 'copyright-materials', 'images', 'dashboard.png'),
  path.join(repoRoot, 'images', 'dashboard.png')
]

const labels = {
  genderMale: '\u7537',
  height: '\u8eab\u9ad8',
  weight: '\u4f53\u91cd',
  milestone: '\u91cc\u7a0b\u7891',
  diary: '\u65e5\u8bb0',
  vaccine: '\u9ebb\u815a\u98ce\u75ab\u82d7'
}

async function ensureDir(dir) {
  await fs.mkdir(dir, { recursive: true })
}

async function resolveUploadImagePath() {
  for (const candidate of uploadImageCandidates) {
    try {
      await fs.access(candidate)
      return candidate
    } catch {
      // try next candidate
    }
  }

  throw new Error(`No upload image found. Checked: ${uploadImageCandidates.join(', ')}`)
}

async function assertOk(response, label) {
  if (!response.ok()) {
    const body = await response.text()
    throw new Error(`${label} failed: ${response.status()} ${body}`)
  }
  return response
}

function logStep(message) {
  console.log(`[capture] ${message}`)
}

async function capture(page, route, fileName, waitSelector = '.el-card') {
  logStep(`Opening ${route}`)
  await page.goto(`${frontendBaseUrl}${route}`, { waitUntil: 'networkidle', timeout: 30000 })
  if (waitSelector) {
    await page.locator(waitSelector).first().waitFor({ state: 'visible', timeout: 15000 }).catch(() => {})
  }
  await page.waitForTimeout(1200)
  await page.screenshot({
    path: path.join(outputDir, fileName),
    fullPage: true
  })
  logStep(`Captured ${fileName}`)
}

async function main() {
  await ensureDir(outputDir)

  const browser = await chromium.launch({ headless: true })
  const context = await browser.newContext({
    viewport: { width: 1440, height: 1024 }
  })
  const page = await context.newPage()

  const stamp = Date.now()
  const username = `softcopy_${stamp}`
  const email = `${username}@example.com`
  const password = 'Softcopy123!'

  const openApi = await request.newContext({ baseURL: backendBaseUrl })

  logStep('Capturing login/register pages')
  await page.goto(`${frontendBaseUrl}/login`, { waitUntil: 'networkidle', timeout: 30000 })
  await page.waitForTimeout(1200)
  await page.screenshot({ path: path.join(outputDir, 'login.png'), fullPage: true })

  await page.goto(`${frontendBaseUrl}/register`, { waitUntil: 'networkidle', timeout: 30000 })
  await page.waitForTimeout(1200)
  await page.screenshot({ path: path.join(outputDir, 'register.png'), fullPage: true })

  logStep('Registering test user through API')
  await assertOk(
    await openApi.post('auth/register', {
      data: {
        username,
        email,
        password
      }
    }),
    'Register user'
  )

  logStep('Logging in through API')
  const loginResponse = await assertOk(
    await openApi.post('auth/login/access-token', {
      form: {
        username,
        password
      }
    }),
    'Login user'
  )
  const loginData = await loginResponse.json()
  const token = loginData.access_token
  if (!token) {
    throw new Error('Login response did not include access_token')
  }

  await page.goto(`${frontendBaseUrl}/login`, { waitUntil: 'networkidle', timeout: 30000 })
  await page.evaluate((savedToken) => window.localStorage.setItem('token', savedToken), token)

  const api = await request.newContext({
    baseURL: backendBaseUrl,
    extraHTTPHeaders: {
      Authorization: `Bearer ${token}`
    }
  })

  logStep('Creating demo baby')
  const babyRes = await assertOk(
    await api.post('babies/', {
      data: {
        name: 'AnAn',
        birth_date: '2025-01-15',
        gender: labels.genderMale,
        id_number: 'TJ202501150001',
        father_name: 'Father Zhao',
        mother_name: 'Mother Li',
        avatar: '',
        blood_type: 'A',
        birth_height: 50,
        birth_weight: 3200,
        allergy_info: 'Mild seafood allergy',
        notes: 'Healthy baby used for documentation screenshots.'
      }
    }),
    'Create baby'
  )
  const baby = await babyRes.json()

  logStep('Creating growth records')
  const createdRecords = []
  const recordPayloads = [
    {
      baby_id: baby.id,
      record_type: labels.height,
      value: '76.5',
      unit: 'cm',
      record_date: '2026-03-01',
      notes: 'Clinic measurement'
    },
    {
      baby_id: baby.id,
      record_type: labels.weight,
      value: '10.2',
      unit: 'kg',
      record_date: '2026-03-01',
      notes: 'Clinic measurement'
    },
    {
      baby_id: baby.id,
      record_type: labels.milestone,
      value: '',
      unit: '',
      record_date: '2026-02-20',
      notes: 'First independent walk'
    },
    {
      baby_id: baby.id,
      record_type: labels.diary,
      value: '',
      unit: '',
      record_date: '2026-04-10',
      notes: 'Called parents actively and stayed cheerful all day.'
    }
  ]

  for (const payload of recordPayloads) {
    const response = await assertOk(await api.post('records/', { data: payload }), `Create record ${payload.record_type}`)
    createdRecords.push(await response.json())
  }

  logStep('Creating vaccination record')
  const vaccinationRes = await assertOk(
    await api.post('vaccinations/', {
      data: {
        baby_id: baby.id,
        vaccine_name: labels.vaccine,
        vaccine_date: '2026-03-15',
        next_due_date: '2026-09-15',
        notes: 'Observed for 30 minutes with no discomfort.'
      }
    }),
    'Create vaccination'
  )
  const vaccination = await vaccinationRes.json()

  logStep('Uploading sample photo')
  const uploadImagePath = await resolveUploadImagePath()
  const imageBuffer = await fs.readFile(uploadImagePath)
  await assertOk(
    await api.post('photos/', {
      multipart: {
        baby_id: String(baby.id),
        title: 'Growth Photo',
        description: 'Sample photo used for software copyright screenshots.',
        photo_date: '2026-04-12',
        file: {
          name: 'growth-photo.png',
          mimeType: 'image/png',
          buffer: imageBuffer
        }
      }
    }),
    'Upload photo'
  )

  await capture(page, '/dashboard', 'dashboard.png', '.welcome-card')
  await capture(page, '/babies', 'baby-list.png', '.baby-card')
  await capture(page, '/babies/add', 'add-baby.png', '.el-form')
  await capture(page, `/babies/${baby.id}`, 'baby-profile.png', '.profile-content')
  await capture(page, `/babies/edit/${baby.id}`, 'edit-baby.png', '.el-form')
  await capture(page, '/records/list', 'growth-records.png', '.el-table')
  await capture(page, `/records/add?babyId=${baby.id}`, 'add-record.png', '.el-form')
  await capture(page, `/records/edit/${createdRecords[0].id}`, 'edit-record.png', '.el-form')
  await capture(page, `/records/report/${baby.id}`, 'growth-report.png', '.report-content')
  await capture(page, '/vaccinations/list', 'vaccination-records.png', '.el-table')
  await capture(page, `/vaccinations/add?babyId=${baby.id}`, 'add-vaccination.png', '.el-form')
  await capture(page, `/vaccinations/edit/${vaccination.id}`, 'edit-vaccination.png', '.el-form')
  await capture(page, `/photos/${baby.id}`, 'photo-gallery.png', '.photos-container')
  await capture(page, `/photos/upload/${baby.id}`, 'photo-upload.png', '.el-form')
  await capture(page, `/chart/${baby.id}`, 'growth-chart.png', '.growth-chart')

  await api.dispose()
  await openApi.dispose()
  await browser.close()
  logStep('All screenshots captured successfully')
}

main().catch((error) => {
  console.error(error)
  process.exitCode = 1
})
