# DD2792 Family Member Medical Summary - SEMOSS MCP Application

A complete SEMOSS MCP application for managing DD2792 (Family Member Medical Summary) forms with HTML/JavaScript frontend, Python MCP backend, and PostgreSQL database integration.

## 📋 Overview

This application provides a digital solution for military family member medical documentation, capturing comprehensive medical information including:
- Demographics and contact information
- Two primary diagnoses with treatment details
- Provider certifications
- Asthma and behavioral health history
- Required healthcare services (60+ specialist types)
- Medical equipment and artificial openings
- Activity limitations

## 🏗️ Architecture

```
dd2792_app/
├── py/
│   └── smss_driver.py          # Python MCP backend with 70+ parameters
├── portals/
│   └── index.html              # HTML/JS frontend with SEMOSS SDK
├── database/
│   └── schema.sql              # PostgreSQL database schema
└── README.md                   # This file
```

## 🚀 Features

### Backend (Python MCP)
- **70+ Parameters**: Flat structure matching all database columns
- **Type Safety**: Type hints for all parameters (Optional[str], Optional[bool])
- **Comprehensive Docstrings**: Full documentation for each parameter
- **Error Handling**: Try-catch blocks with meaningful error messages
- **Data Transformation**: CamelCase to SNAKE_CASE mapping
- **Return Format**: Standardized `{success, data, message}` response

### Frontend (HTML/JavaScript)
- **8 Major Sections**: 
  1. Demographics/Certification (17 fields)
  2. Primary Diagnosis (11 fields)
  3. Secondary Diagnosis (11 fields)
  4. Provider Information (3 fields)
  5. Asthma History (11 fields)
  6. Behavioral Health (5 fields)
  7. Healthcare Services (60+ checkboxes)
  8. Equipment & Limitations (25+ checkboxes + textarea)

- **Field Types**:
  - Radio buttons for single-select (form purpose, gender, branch, prognosis)
  - Text inputs for names, IDs, addresses
  - Email inputs with validation
  - Number inputs for visit counts
  - Textareas for detailed descriptions
  - Checkboxes for boolean and multi-select fields
  - Conditional detail fields (shown when parent checkbox is checked)

- **Data Handling**:
  - Flat data structure (no nested objects)
  - Multi-select arrays converted to comma-separated strings
  - SQL injection prevention with escape functions
  - Real-time form validation

### Database (PostgreSQL)
- **70+ Columns**: Complete field coverage
- **Indexed Fields**: Optimized queries on family name, sponsor ID, date
- **Sample Queries**: 8 pre-written queries for common operations
- **Comments**: Full documentation on table and columns

## 📦 Installation

### Prerequisites
1. SEMOSS Platform access
2. PostgreSQL database
3. Python environment with MCP support
4. Web browser (Chrome, Firefox, Safari, Edge)

### Step 1: Database Setup

1. Create a PostgreSQL database in SEMOSS:
   ```
   Go to SEMOSS Admin Panel → Databases → Create New Database
   - Type: PostgreSQL
   - Name: DD2792_Forms
   ```

2. Execute the schema:
   ```sql
   -- Run the contents of database/schema.sql
   -- This will create the DD2792_FORM_SUBMISSIONS table
   ```

3. Note your database UUID (e.g., `55d3807b-ac71-46b2-8485-a9d5535945d9`)

### Step 2: MCP Backend Setup

1. Copy `py/smss_driver.py` to your SEMOSS application's Python directory

2. The MCP server will auto-generate the schema in `mcp/py_mcp.json`

3. Verify the MCP tools are registered:
   ```python
   # Tools should include:
   # - fill_dd2792_form (70+ parameters)
   # - get_dd2792_submissions (3 parameters)
   ```

### Step 3: Frontend Configuration

1. Update the database ID in `portals/index.html`:
   ```javascript
   const dbId = "YOUR_DATABASE_ID"; // Line ~990
   ```

2. Update the SEMOSS environment configuration:
   ```html
   <script id="semoss-env" type="application/json">
   {
     "APP": "YOUR_APP_ID",
     "MODULE": "/cfg-ai-dev/Monolith"
   }
   </script>
   ```

3. Deploy to SEMOSS:
   ```
   - Upload index.html to your application's portals/ directory
   - Set as the default portal page
   ```

## 🎯 Usage

### Filling Out a Form

1. Navigate to the application URL in SEMOSS
2. Wait for "System ready" confirmation message
3. Fill out the form sections:
   - **Required fields**: Form Purpose, Family Name, Sponsor Name, Primary Diagnosis, Provider Name
   - **Optional fields**: All other fields can be left blank
4. Click "Submit Form"
5. Success message will confirm submission

### Form Sections Guide

#### 1. Demographics (Required)
- Form purpose (5 options)
- Family member and sponsor names
- Contact information
- Military details (branch, grade, assignment)

#### 2. Primary Diagnosis (Required)
- Diagnosis description and ICD code
- Prognosis (6 levels)
- Annual visit counts (outpatient, ER, hospital, ICU)
- Medication details (name, dosage, frequency)
- Treatment plan

#### 3. Secondary Diagnosis (Optional)
- Same structure as primary diagnosis
- Use for patients with multiple conditions

#### 4. Provider Certification (Required)
- Provider name
- Signature and date

#### 5. Asthma History (Optional)
- Check "Not Applicable" to skip
- Known triggers and details
- Medication use (oral steroids)
- Emergency visits and hospitalizations
- Conditional detail fields appear when checkboxes are checked

#### 6. Behavioral Health (Optional)
- Check "Not Applicable" to skip
- History of behavioral health concerns
- Suicidal behaviors (with detail field)
- Substance misuse

#### 7. Healthcare Services (Optional)
- Select all required specialists (60+ options)
- Categories: Primary care, specialists, therapists
- Examples: Endocrinologist, Cardiologist, Physical Therapist

#### 8. Equipment & Limitations (Optional)
- **Artificial Openings**: Gastrostomy, Colostomy, Tracheostomy, etc. (7 options)
- **Medical Equipment**: Insulin Pump, CPAP, Wheelchair, etc. (16 options)
- **Limitations**: Free-text description of restrictions

### Querying Submissions

```javascript
// Get recent submissions
const pixel = `Database(database="${dbId}")|Query("<encode>
  SELECT * FROM DD2792_FORM_SUBMISSIONS 
  ORDER BY DATE_CREATED DESC 
  LIMIT 10
</encode>")|Collect(10);`;
const result = await runPixel(pixel);
```

```javascript
// Search by family name
const pixel = `Database(database="${dbId}")|Query("<encode>
  SELECT * FROM DD2792_FORM_SUBMISSIONS 
  WHERE FAMILY_NAME LIKE '%Doe%'
  ORDER BY DATE_CREATED DESC
</encode>")|Collect(10);`;
const result = await runPixel(pixel);
```

```javascript
// Using MCP tool
const mcpParams = {
  tool_name: 'get_dd2792_submissions',
  arguments: {
    familyName: 'Doe',
    limit: 10
  }
};
const result = await runPixel(`RunMCPTool(toolName=["get_dd2792_submissions"], arguments=[${JSON.stringify(mcpParams.arguments)}]);`);
```

## 🔧 Configuration

### Environment Variables

```javascript
// In index.html
const semossEnvScript = document.getElementById('semoss-env');
const envConfig = {
  APP: "YOUR_APP_ID",        // Your SEMOSS application ID
  MODULE: "/cfg-ai-dev/Monolith"  // SEMOSS module URL
};
```

### Database Connection

```javascript
// Update database ID in form submission handler
const dbId = "55d3807b-ac71-46b2-8485-a9d5535945d9"; // Replace with your DB ID
```

### MCP Configuration

```python
# In smss_driver.py
# No configuration needed - parameters are auto-documented
# The function signature defines the MCP schema
```

## 📊 Data Model

### Field Mapping (CamelCase → SNAKE_CASE)

| Frontend Field | Database Column | Type | Notes |
|----------------|----------------|------|-------|
| `familyName` | `FAMILY_NAME` | VARCHAR(255) | Required |
| `sponsorDodId` | `SPONSOR_DOD_ID` | VARCHAR(50) | Indexed |
| `diagnosis1IcdCode` | `DIAGNOSIS1_ICD_CODE` | VARCHAR(50) | ICD-10 code |
| `asthmaNotApplicable` | `ASTHMA_NOT_APPLICABLE` | BOOLEAN | Default: false |
| `healthCareRequired` | `HEALTH_CARE_REQUIRED` | TEXT | Comma-separated |
| `limitations` | `LIMITATIONS` | TEXT | Free-form text |

### Multi-Select Fields

These fields store comma-separated values:
- `HEALTH_CARE_REQUIRED`: "ENDOCRINOLOGIST - PEDIATRIC,DIETITIAN,CARDIOLOGIST - ADULT"
- `ARTIFICIAL_OPENINGS`: "GASTROSTOMY,TRACHEOSTOMY"
- `MEDICAL_EQUIPMENT`: "INSULIN PUMP,HOME OXYGEN THERAPY,WHEELCHAIR"

To query:
```sql
WHERE HEALTH_CARE_REQUIRED LIKE '%ENDOCRINOLOGIST%'
```

## 🐛 Troubleshooting

### Common Issues

**1. "Initialization failed" error**
- Check that APP ID and MODULE are correct in `<script id="semoss-env">`
- Verify SEMOSS SDK is loading from CDN
- Check browser console for CORS errors

**2. Form submission fails**
- Verify database ID is correct
- Check that database table exists
- Ensure required fields are filled
- Check browser console for SQL errors

**3. MCP tool not found**
- Verify `smss_driver.py` is in the correct directory
- Check MCP schema generation in `mcp/py_mcp.json`
- Restart the SEMOSS application

**4. Checkboxes not working**
- Ensure class names match (`healthCareRequired`, `artificialOpenings`, `medicalEquipment`)
- Check JavaScript console for errors
- Verify event listeners are attached

**5. Detail fields not showing**
- Check that parent checkbox IDs match JavaScript event listeners
- Verify conditional display logic in form submission handler

### Debug Mode

Enable detailed logging:
```javascript
// Add to form submission handler
console.log('Form Data:', data);
console.log('SQL Query:', insertSQL);
console.log('MCP Response:', response);
```

## 🔒 Security

### SQL Injection Prevention
```javascript
const escapeSQL = (str) => {
    if (str === null || str === undefined) return 'NULL';
    return `'${String(str).replace(/'/g, "''")}'`;
};
```

### Data Validation
- Required fields enforced with HTML5 validation
- Email fields use type="email" for format checking
- Number fields use type="number" with min="0"
- Checkbox states validated before submission

### Access Control
- Implement SEMOSS user authentication
- Add role-based access for viewing/editing submissions
- Audit trail with SUBMITTER field

## 📈 Performance

### Optimization Tips
1. **Database Indexes**: Already created on common search fields
2. **Lazy Loading**: Consider paginating large result sets
3. **Caching**: Cache specialist lists and dropdown options
4. **Batch Operations**: Use transactions for bulk inserts

### Expected Performance
- Form load time: < 2 seconds
- Form submission: < 3 seconds
- Query 100 records: < 1 second
- Query with text search: < 2 seconds

## 🧪 Testing

### Test Data

```javascript
// Sample submission for testing
const testData = {
  formPurpose: "Initial Enrollment",
  familyName: "John Doe",
  sponsorName: "Jane Doe",
  sponsorDodId: "1234567890",
  familyMemberGender: "Male",
  familyMemberDob: "2010-01-15",
  diagnosis1Diagnosis: "Type 1 Diabetes",
  diagnosis1IcdCode: "E10.9",
  diagnosis1Prognosis: "Good",
  diagnosis1OutpatientVisits: "12",
  diagnosis1Medication: "Insulin",
  diagnosis1TreatmentPlan: "Daily insulin injections, regular blood glucose monitoring",
  providerName: "Dr. Smith",
  healthCareRequired: "ENDOCRINOLOGIST - PEDIATRIC,DIETITIAN",
  medicalEquipment: "INSULIN PUMP"
};
```

### Test Cases
1. ✅ Submit form with only required fields
2. ✅ Submit form with all fields filled
3. ✅ Submit form with multi-select checkboxes
4. ✅ Submit form with asthma history and details
5. ✅ Submit form with behavioral health concerns
6. ✅ Query submissions by family name
7. ✅ Query submissions by sponsor DoD ID
8. ✅ Reset form and verify all fields cleared

## 📝 License

This application is developed for use within the SEMOSS platform. Contact your SEMOSS administrator for licensing information.

## 🤝 Support

For issues or questions:
1. Check the Troubleshooting section above
2. Review SEMOSS documentation at https://semoss.org
3. Contact your SEMOSS administrator
4. Check SEMOSS SDK documentation at https://www.npmjs.com/package/@semoss/sdk

## 🔄 Version History

### Version 1.0.0 (December 2025)
- Initial release
- 70+ form fields across 8 sections
- Python MCP backend with comprehensive docstrings
- PostgreSQL database with indexed fields
- HTML/JavaScript frontend with SEMOSS SDK integration
- Multi-select checkbox arrays
- Conditional detail fields
- SQL injection prevention
- Form validation and error handling

## 🚀 Future Enhancements

Potential improvements:
- [ ] PDF export of submitted forms
- [ ] Form revision history and versioning
- [ ] Email notifications on submission
- [ ] Advanced search with multiple filters
- [ ] Dashboard with statistics and charts
- [ ] File attachments (medical records, images)
- [ ] Multi-language support
- [ ] Mobile-responsive design improvements
- [ ] Offline form filling with sync
- [ ] Form templates and auto-fill

## 📞 Contact

For application-specific questions, contact your SEMOSS administrator.
