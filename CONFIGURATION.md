# DD2792 Application Configuration Guide

## Quick Start Configuration

### 1. Database Setup

```sql
-- Execute this in your PostgreSQL database
CREATE TABLE DD2792_FORM_SUBMISSIONS (
    ID SERIAL PRIMARY KEY,
    DATE_CREATED DATE NOT NULL DEFAULT CURRENT_DATE,
    SUBMITTER VARCHAR(255) NOT NULL,
    -- ... (see database/schema.sql for full schema)
);
```

**Get your Database UUID:**
- Go to SEMOSS Admin Panel → Databases
- Find your DD2792 database
- Copy the UUID (e.g., `55d3807b-ac71-46b2-8485-a9d5535945d9`)

### 2. Update Frontend Configuration

In `portals/index.html`, find and update these lines:

```javascript
// Line ~5: Update your SEMOSS application ID
<script id="semoss-env" type="application/json">
{
  "APP": "655bdfe4-4961-492a-949a-7eb4449e7794",  // ← YOUR APP ID HERE
  "MODULE": "/cfg-ai-dev/Monolith"
}
</script>

// Line ~990: Update your database ID
const dbId = "55d3807b-ac71-46b2-8485-a9d5535945d9"; // ← YOUR DATABASE ID HERE
```

### 3. Deploy Python MCP

1. Copy `py/smss_driver.py` to your SEMOSS app directory
2. The MCP schema will auto-generate
3. Restart your SEMOSS application

## Configuration Examples

### Healthcare Services (60+ options)

Complete list of available healthcare services:
```javascript
const healthcareServices = [
  "ALLERGIST / IMMUNOLOGIST",
  "APPLIED BEHAVIOR ANALYST",
  "AUDIOLOGIST",
  "BEHAVIOR ANALYST",
  "CARDIOLOGIST - ADULT",
  "CARDIOLOGIST - PEDIATRIC",
  "DERMATOLOGIST",
  "DIETITIAN",
  "ENDOCRINOLOGIST - ADULT",
  "ENDOCRINOLOGIST - PEDIATRIC",
  "GASTROENTEROLOGIST - ADULT",
  "GASTROENTEROLOGIST - PEDIATRIC",
  "GENETICIST",
  "HEMATOLOGIST / ONCOLOGIST - ADULT",
  "HEMATOLOGIST / ONCOLOGIST - PEDIATRIC",
  "NEPHROLOGIST",
  "NEUROLOGIST - ADULT",
  "NEUROLOGIST - PEDIATRIC",
  "OCCUPATIONAL THERAPIST - ADULT",
  "OCCUPATIONAL THERAPIST - PEDIATRIC",
  "OPHTHALMOLOGIST - ADULT",
  "OPHTHALMOLOGIST - PEDIATRIC",
  "ORTHOPEDIC SURGEON - ADULT",
  "ORTHOPEDIC SURGEON - PEDIATRIC",
  "PEDIATRICIAN",
  "PHYSICAL THERAPIST",
  "PSYCHIATRIST - ADULT",
  "PSYCHIATRIST - PEDIATRIC",
  "PSYCHOLOGIST - ADULT",
  "PSYCHOLOGIST - PEDIATRIC",
  "PULMONOLOGIST - ADULT",
  "PULMONOLOGIST - PEDIATRIC",
  "RHEUMATOLOGIST",
  "SPEECH AND LANGUAGE PATHOLOGIST",
  "UROLOGIST - ADULT",
  "UROLOGIST - PEDIATRIC",
  "OTHER SPECIALIST"
];
```

### Artificial Openings (7 options)

```javascript
const artificialOpenings = [
  "GASTROSTOMY",
  "COLOSTOMY",
  "TRACHEOSTOMY",
  "ILEOSTOMY",
  "CSF SHUNT",
  "OTHER UNSPECIFIED OPENING",
  "OTHER UNSPECIFIED PROSTHETICS"
];
```

### Medical Equipment (16 options)

```javascript
const medicalEquipment = [
  "APNEA HOME MONITOR",
  "HOME VENTILATOR",
  "COCHLEAR IMPLANT",
  "INSULIN PUMP",
  "CPAP THERAPY",
  "INTERNAL DEFIBRILLATOR",
  "FEEDING PUMP",
  "PACEMAKER",
  "HEARING AIDS",
  "SPLINTS/BRACES/ORTHOTICS",
  "HOME DIALYSIS MACHINE",
  "SUCTION MACHINE",
  "HOME NEBULIZER",
  "WHEELCHAIR",
  "HOME OXYGEN THERAPY",
  "OTHER"
];
```

## Field Validation Rules

### Required Fields
```javascript
const requiredFields = [
  'formPurpose',      // Radio: 5 options
  'familyName',       // Text: max 255 chars
  'sponsorName',      // Text: max 255 chars
  'diagnosis1Diagnosis', // Textarea: required
  'providerName'      // Text: max 255 chars
];
```

### Field Types and Validation
```javascript
const fieldValidation = {
  // Email fields
  email: {
    fields: ['homeEmail', 'sponsorOfficialEmail'],
    pattern: /^[^\s@]+@[^\s@]+\.[^\s@]+$/
  },
  
  // Phone fields
  phone: {
    fields: ['homePhone', 'dutyPhone'],
    pattern: /^\+?[\d\s\-\(\)]+$/
  },
  
  // Number fields (0 or positive)
  number: {
    fields: [
      'diagnosis1OutpatientVisits',
      'diagnosis1ErVisits',
      'diagnosis1Hospitalizations',
      'diagnosis1IcuAdmissions',
      'diagnosis2OutpatientVisits',
      'diagnosis2ErVisits',
      'diagnosis2Hospitalizations',
      'diagnosis2IcuAdmissions'
    ],
    min: 0
  },
  
  // Date fields
  date: {
    fields: ['familyMemberDob', 'providerDate'],
    format: 'YYYY-MM-DD'
  }
};
```

## Database Query Examples

### 1. Search by Family Name
```javascript
const searchByName = async (name) => {
  const pixel = `Database(database="${dbId}")|Query("<encode>
    SELECT * FROM DD2792_FORM_SUBMISSIONS 
    WHERE FAMILY_NAME LIKE '%${name}%'
    ORDER BY DATE_CREATED DESC
    LIMIT 50
  </encode>")|Collect(50);`;
  
  const result = await runPixel(pixel);
  return result;
};
```

### 2. Search by Sponsor DoD ID
```javascript
const searchBySponsorId = async (dodId) => {
  const pixel = `Database(database="${dbId}")|Query("<encode>
    SELECT * FROM DD2792_FORM_SUBMISSIONS 
    WHERE SPONSOR_DOD_ID = '${dodId}'
    ORDER BY DATE_CREATED DESC
  </encode>")|Collect(100);`;
  
  const result = await runPixel(pixel);
  return result;
};
```

### 3. Get Recent Submissions
```javascript
const getRecentSubmissions = async (days = 30) => {
  const pixel = `Database(database="${dbId}")|Query("<encode>
    SELECT * FROM DD2792_FORM_SUBMISSIONS 
    WHERE DATE_CREATED >= CURRENT_DATE - INTERVAL '${days} days'
    ORDER BY DATE_CREATED DESC
  </encode>")|Collect(100);`;
  
  const result = await runPixel(pixel);
  return result;
};
```

### 4. Filter by Required Healthcare Service
```javascript
const getByHealthcareService = async (service) => {
  const pixel = `Database(database="${dbId}")|Query("<encode>
    SELECT FAMILY_NAME, SPONSOR_NAME, HEALTH_CARE_REQUIRED, DATE_CREATED
    FROM DD2792_FORM_SUBMISSIONS 
    WHERE HEALTH_CARE_REQUIRED LIKE '%${service}%'
    ORDER BY DATE_CREATED DESC
  </encode>")|Collect(100);`;
  
  const result = await runPixel(pixel);
  return result;
};
```

### 5. Get Asthma-Related Submissions
```javascript
const getAsthmaSubmissions = async () => {
  const pixel = `Database(database="${dbId}")|Query("<encode>
    SELECT FAMILY_NAME, SPONSOR_NAME, DATE_CREATED
    FROM DD2792_FORM_SUBMISSIONS 
    WHERE ASTHMA_HAS_HISTORY = TRUE
       OR ASTHMA_ER_VISITS = TRUE
       OR ASTHMA_HOSPITALIZATIONS = TRUE
       OR ASTHMA_ICU_ADMISSIONS = TRUE
    ORDER BY DATE_CREATED DESC
  </encode>")|Collect(100);`;
  
  const result = await runPixel(pixel);
  return result;
};
```

### 6. Statistics by Branch
```javascript
const getStatsByBranch = async () => {
  const pixel = `Database(database="${dbId}")|Query("<encode>
    SELECT 
      SPONSOR_BRANCH,
      COUNT(*) as total_submissions,
      COUNT(DISTINCT SPONSOR_DOD_ID) as unique_sponsors
    FROM DD2792_FORM_SUBMISSIONS
    WHERE SPONSOR_BRANCH IS NOT NULL
    GROUP BY SPONSOR_BRANCH
    ORDER BY total_submissions DESC
  </encode>")|Collect(10);`;
  
  const result = await runPixel(pixel);
  return result;
};
```

## MCP Tool Usage Examples

### 1. Submit Form via MCP
```javascript
const submitFormMCP = async (formData) => {
  const mcpParams = {
    tool_name: 'fill_dd2792_form',
    arguments: {
      // Demographics
      formPurpose: formData.formPurpose,
      familyName: formData.familyName,
      sponsorName: formData.sponsorName,
      sponsorDodId: formData.sponsorDodId,
      familyMemberGender: formData.familyMemberGender,
      familyMemberDob: formData.familyMemberDob,
      // ... all other fields
      
      // Multi-select arrays (as comma-separated strings)
      healthCareRequired: formData.healthCareRequired.join(','),
      artificialOpenings: formData.artificialOpenings.join(','),
      medicalEquipment: formData.medicalEquipment.join(','),
      
      // System
      submitter: 'Web Form'
    }
  };
  
  const pixel = `RunMCPTool(
    toolName=["fill_dd2792_form"], 
    arguments=[${JSON.stringify(mcpParams.arguments)}]
  );`;
  
  const result = await runPixel(pixel);
  return result;
};
```

### 2. Query Submissions via MCP
```javascript
const querySubmissionsMCP = async (familyName, sponsorDodId, limit = 10) => {
  const mcpParams = {
    tool_name: 'get_dd2792_submissions',
    arguments: {
      familyName: familyName || null,
      sponsorDodId: sponsorDodId || null,
      limit: limit
    }
  };
  
  const pixel = `RunMCPTool(
    toolName=["get_dd2792_submissions"], 
    arguments=[${JSON.stringify(mcpParams.arguments)}]
  );`;
  
  const result = await runPixel(pixel);
  return result;
};
```

## Python MCP Examples

### 1. Using the MCP Tool Directly
```python
from ai_server import insight

# Call the fill_dd2792_form tool
result = insight.actions.runMCPTool(
    tool_name="fill_dd2792_form",
    arguments={
        "familyName": "John Doe",
        "sponsorName": "Jane Doe",
        "diagnosis1Diagnosis": "Type 1 Diabetes",
        "diagnosis1IcdCode": "E10.9",
        "healthCareRequired": "ENDOCRINOLOGIST - PEDIATRIC,DIETITIAN",
        "medicalEquipment": "INSULIN PUMP"
    }
)

print(result)
```

### 2. Querying with Database Engine
```python
from ai_server import DatabaseEngine

# Initialize database engine
db = DatabaseEngine(engine_id="YOUR_DATABASE_ID")

# Query submissions
query = """
SELECT * FROM DD2792_FORM_SUBMISSIONS 
WHERE FAMILY_NAME LIKE '%Doe%'
ORDER BY DATE_CREATED DESC
LIMIT 10
"""

results = db.execQuery(query=query)
print(results)
```

## Customization Options

### 1. Adding New Healthcare Services
```javascript
// In index.html, add to the healthCareRequired section
<div class="checkbox-item">
    <input type="checkbox" class="healthCareRequired" value="NEW_SPECIALIST">
    <label>New Specialist Type</label>
</div>
```

### 2. Adding Custom Validation
```javascript
// In form submission handler
const validateForm = (data) => {
  const errors = [];
  
  // Example: Require email if phone is not provided
  if (!data.homePhone && !data.homeEmail) {
    errors.push('Either home phone or email is required');
  }
  
  // Example: Validate ICD code format
  if (data.diagnosis1IcdCode && !/^[A-Z]\d{2}/.test(data.diagnosis1IcdCode)) {
    errors.push('Invalid ICD code format');
  }
  
  return errors;
};
```

### 3. Adding Export Functionality
```javascript
const exportToCSV = (data) => {
  const headers = Object.keys(data[0]);
  const csv = [
    headers.join(','),
    ...data.map(row => headers.map(h => `"${row[h] || ''}"`).join(','))
  ].join('\n');
  
  const blob = new Blob([csv], { type: 'text/csv' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = `dd2792_submissions_${new Date().toISOString().split('T')[0]}.csv`;
  a.click();
};
```

## Troubleshooting Configuration

### Issue: Database connection fails
```javascript
// Test database connection
const testDbConnection = async () => {
  try {
    const pixel = `Database(database="${dbId}")|Query("<encode>
      SELECT COUNT(*) as count FROM DD2792_FORM_SUBMISSIONS
    </encode>")|Collect(1);`;
    
    const result = await runPixel(pixel);
    console.log('Database connected:', result);
    return true;
  } catch (error) {
    console.error('Database connection failed:', error);
    return false;
  }
};
```

### Issue: MCP tool not found
```javascript
// List available MCP tools
const listMCPTools = async () => {
  const pixel = `ListMCPTools();`;
  const result = await runPixel(pixel);
  console.log('Available MCP Tools:', result);
  return result;
};
```

### Issue: Form data not submitting
```javascript
// Debug form data
document.getElementById('dd2792-form').addEventListener('submit', (e) => {
  e.preventDefault();
  
  const formData = new FormData(e.target);
  const data = Object.fromEntries(formData.entries());
  
  console.log('Form Data:', data);
  console.log('Required Fields:', {
    formPurpose: data.formPurpose,
    familyName: data.familyName,
    sponsorName: data.sponsorName,
    diagnosis1Diagnosis: data.diagnosis1Diagnosis,
    providerName: data.providerName
  });
  
  // Check for missing required fields
  const missing = [];
  if (!data.formPurpose) missing.push('formPurpose');
  if (!data.familyName) missing.push('familyName');
  if (!data.sponsorName) missing.push('sponsorName');
  if (!data.diagnosis1Diagnosis) missing.push('diagnosis1Diagnosis');
  if (!data.providerName) missing.push('providerName');
  
  if (missing.length > 0) {
    console.error('Missing required fields:', missing);
    alert(`Please fill out: ${missing.join(', ')}`);
    return;
  }
  
  // Continue with submission...
});
```

## Environment-Specific Configuration

### Development
```javascript
const config = {
  APP: "dev-app-id",
  MODULE: "/cfg-ai-dev/Monolith",
  DATABASE_ID: "dev-database-id",
  DEBUG: true
};
```

### Production
```javascript
const config = {
  APP: "prod-app-id",
  MODULE: "/cfg-ai-prod/Monolith",
  DATABASE_ID: "prod-database-id",
  DEBUG: false
};
```

## Performance Tuning

### 1. Optimize Database Queries
```sql
-- Add composite indexes for common query patterns
CREATE INDEX idx_dd2792_family_sponsor ON DD2792_FORM_SUBMISSIONS(FAMILY_NAME, SPONSOR_DOD_ID);
CREATE INDEX idx_dd2792_date_submitter ON DD2792_FORM_SUBMISSIONS(DATE_CREATED, SUBMITTER);
```

### 2. Implement Caching
```javascript
const cache = new Map();

const getCachedData = async (key, fetchFn, ttl = 60000) => {
  const cached = cache.get(key);
  if (cached && Date.now() - cached.timestamp < ttl) {
    return cached.data;
  }
  
  const data = await fetchFn();
  cache.set(key, { data, timestamp: Date.now() });
  return data;
};
```

### 3. Batch Operations
```javascript
const batchInsert = async (submissions) => {
  const values = submissions.map(s => `(
    '${s.familyName}',
    '${s.sponsorName}',
    '${s.diagnosis1Diagnosis}',
    -- ... all fields
  )`).join(',');
  
  const pixel = `Database(database="${dbId}")|Query("<encode>
    INSERT INTO DD2792_FORM_SUBMISSIONS (...) VALUES ${values}
  </encode>")|AdminExecQuery();`;
  
  return await runPixel(pixel);
};
```
