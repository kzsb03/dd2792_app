# DD2792 Application Deployment Checklist

Complete this checklist to ensure successful deployment of the DD2792 Form application.

## Pre-Deployment

### ✅ Environment Setup
- [ ] SEMOSS Platform access confirmed
- [ ] Application UUID obtained: `_______________________`
- [ ] PostgreSQL database access confirmed
- [ ] Database UUID obtained: `_______________________`
- [ ] Python MCP support enabled
- [ ] Web browser tested (Chrome/Firefox/Safari/Edge)

### ✅ File Preparation
- [ ] `py/smss_driver.py` - Python MCP backend ready
- [ ] `portals/index.html` - Frontend HTML/JS ready
- [ ] `database/schema.sql` - Database schema ready
- [ ] `README.md` - Documentation reviewed
- [ ] `CONFIGURATION.md` - Configuration guide reviewed
- [ ] `TEST_DATA.md` - Test cases prepared

## Database Deployment

### Step 1: Create Database
- [ ] Navigate to SEMOSS Admin Panel → Databases
- [ ] Click "Create New Database"
- [ ] Select type: **PostgreSQL**
- [ ] Enter name: **DD2792_Forms** (or your preferred name)
- [ ] Configure connection details:
  - [ ] Host: `_______________________`
  - [ ] Port: `_______________________`
  - [ ] Database name: `_______________________`
  - [ ] Username: `_______________________`
  - [ ] Password: (configured securely)
- [ ] Test connection successful
- [ ] Copy Database UUID: `_______________________`

### Step 2: Execute Schema
- [ ] Open database query interface
- [ ] Copy contents of `database/schema.sql`
- [ ] Execute schema creation script
- [ ] Verify table created:
  ```sql
  SELECT * FROM DD2792_FORM_SUBMISSIONS LIMIT 1;
  ```
- [ ] Verify indexes created:
  ```sql
  SELECT indexname FROM pg_indexes 
  WHERE tablename = 'dd2792_form_submissions';
  ```
- [ ] Expected indexes:
  - [ ] `idx_dd2792_family_name`
  - [ ] `idx_dd2792_sponsor_dod_id`
  - [ ] `idx_dd2792_date_created`
  - [ ] `idx_dd2792_submitter`

### Step 3: Test Database
- [ ] Execute test query:
  ```sql
  SELECT COUNT(*) FROM DD2792_FORM_SUBMISSIONS;
  ```
- [ ] Result: 0 rows (empty table confirmed)

## Backend Deployment

### Step 1: Deploy Python MCP
- [ ] Navigate to application directory: `py/`
- [ ] Upload `smss_driver.py` to application
- [ ] Verify file location: `/path/to/app/py/smss_driver.py`
- [ ] Restart SEMOSS application/service

### Step 2: Verify MCP Tools
- [ ] Check MCP schema generation:
  - [ ] File exists: `mcp/py_mcp.json`
  - [ ] Contains `fill_dd2792_form` tool (70+ parameters)
  - [ ] Contains `get_dd2792_submissions` tool (3 parameters)

### Step 3: Test MCP Tools
- [ ] Test tool listing:
  ```javascript
  const result = await runPixel('ListMCPTools();');
  console.log(result);
  ```
- [ ] Verify tools appear in list:
  - [ ] `fill_dd2792_form`
  - [ ] `get_dd2792_submissions`

- [ ] Test tool execution:
  ```javascript
  const testCall = await runPixel(`
    RunMCPTool(
      toolName=["fill_dd2792_form"], 
      arguments=[{
        "familyName": "Test User",
        "sponsorName": "Test Sponsor",
        "diagnosis1Diagnosis": "Test Diagnosis"
      }]
    );
  `);
  console.log(testCall);
  ```
- [ ] Result: Success response received

## Frontend Deployment

### Step 1: Configure Frontend
- [ ] Open `portals/index.html`
- [ ] Update line ~5 - SEMOSS environment:
  ```html
  <script id="semoss-env" type="application/json">
  {
    "APP": "YOUR_APP_ID_HERE",
    "MODULE": "/cfg-ai-dev/Monolith"
  }
  </script>
  ```
  - [ ] Replace `YOUR_APP_ID_HERE` with: `_______________________`
  - [ ] Confirm MODULE path: `/cfg-ai-dev/Monolith`

- [ ] Update line ~990 - Database ID:
  ```javascript
  const dbId = "YOUR_DATABASE_ID_HERE";
  ```
  - [ ] Replace `YOUR_DATABASE_ID_HERE` with: `_______________________`

### Step 2: Deploy Frontend
- [ ] Navigate to application portals directory
- [ ] Upload `index.html` to `portals/`
- [ ] Set as default portal page
- [ ] Clear browser cache

### Step 3: Test Frontend
- [ ] Navigate to application URL: `_______________________`
- [ ] Wait for page load
- [ ] Verify "System ready" message appears
- [ ] Check browser console for errors (should be none)

## Integration Testing

### Test 1: Form Load
- [ ] All 8 sections visible
- [ ] All form fields rendered correctly
- [ ] Radio buttons selectable
- [ ] Checkboxes clickable
- [ ] Text inputs functional
- [ ] Dropdown menus populated

### Test 2: Form Validation
- [ ] Try submitting empty form
- [ ] Required field warnings appear:
  - [ ] Form Purpose
  - [ ] Family Name
  - [ ] Sponsor Name
  - [ ] Diagnosis 1
  - [ ] Provider Name
- [ ] Fill required fields
- [ ] Form allows submission

### Test 3: Conditional Fields
- [ ] Check "Asthma Triggers" → Detail field appears
- [ ] Uncheck "Asthma Triggers" → Detail field hides
- [ ] Check "Asthma Oral Steroids" → Detail field appears
- [ ] Check "Behavioral Health Suicidal Behaviors" → Detail field appears
- [ ] All conditional fields working correctly

### Test 4: Multi-Select Checkboxes
- [ ] Select multiple "Health Care Required" options
- [ ] Select multiple "Artificial Openings" options
- [ ] Select multiple "Medical Equipment" options
- [ ] Selections maintain state
- [ ] Can unselect individual items

### Test 5: Form Submission
- [ ] Fill out complete form with test data (see TEST_DATA.md)
- [ ] Click "Submit Form"
- [ ] Success message appears
- [ ] Check database for new record:
  ```sql
  SELECT * FROM DD2792_FORM_SUBMISSIONS 
  ORDER BY DATE_CREATED DESC LIMIT 1;
  ```
- [ ] Verify data saved correctly:
  - [ ] Family name matches
  - [ ] All fields populated correctly
  - [ ] Multi-select fields are comma-separated
  - [ ] Boolean fields are TRUE/FALSE
  - [ ] Date created is today

### Test 6: Form Reset
- [ ] Fill out form partially
- [ ] Click "Reset Form"
- [ ] All fields cleared
- [ ] Multi-select checkboxes unchecked
- [ ] Conditional detail fields hidden

## Load Test Data

### Using Test Cases
- [ ] Navigate to TEST_DATA.md
- [ ] Copy Test Case 1 (Diabetes patient)
- [ ] Submit via form
- [ ] Verify in database
- [ ] Repeat for Test Cases 2-5
- [ ] All test cases submitted successfully

### Verify Test Data
- [ ] Query total submissions:
  ```sql
  SELECT COUNT(*) FROM DD2792_FORM_SUBMISSIONS;
  ```
- [ ] Expected: 5 records (if using test cases 1-5)

- [ ] Query by name:
  ```sql
  SELECT FAMILY_NAME, DIAGNOSIS1_DIAGNOSIS 
  FROM DD2792_FORM_SUBMISSIONS;
  ```
- [ ] Expected results:
  - [ ] Emily Johnson - Type 1 Diabetes
  - [ ] Daniel Martinez - Asthma
  - [ ] Sophia Williams - Autism Spectrum
  - [ ] Nathan Thompson - Cerebral Palsy
  - [ ] Isabella Garcia - Cardiac condition

## Query Testing

### Test Query 1: Search by Name
```javascript
const pixel = `Database(database="${dbId}")|Query("<encode>
  SELECT * FROM DD2792_FORM_SUBMISSIONS 
  WHERE FAMILY_NAME LIKE '%Johnson%'
</encode>")|Collect(10);`;
const result = await runPixel(pixel);
```
- [ ] Executed successfully
- [ ] Returns Emily Johnson record

### Test Query 2: Search by Sponsor
```javascript
const pixel = `Database(database="${dbId}")|Query("<encode>
  SELECT * FROM DD2792_FORM_SUBMISSIONS 
  WHERE SPONSOR_DOD_ID = '1234567890'
</encode>")|Collect(10);`;
const result = await runPixel(pixel);
```
- [ ] Executed successfully
- [ ] Returns correct sponsor record

### Test Query 3: Recent Submissions
```javascript
const pixel = `Database(database="${dbId}")|Query("<encode>
  SELECT * FROM DD2792_FORM_SUBMISSIONS 
  WHERE DATE_CREATED >= CURRENT_DATE - INTERVAL '7 days'
  ORDER BY DATE_CREATED DESC
</encode>")|Collect(100);`;
const result = await runPixel(pixel);
```
- [ ] Executed successfully
- [ ] Returns recent submissions

### Test Query 4: Healthcare Services
```javascript
const pixel = `Database(database="${dbId}")|Query("<encode>
  SELECT FAMILY_NAME, HEALTH_CARE_REQUIRED 
  FROM DD2792_FORM_SUBMISSIONS 
  WHERE HEALTH_CARE_REQUIRED LIKE '%ENDOCRINOLOGIST%'
</encode>")|Collect(10);`;
const result = await runPixel(pixel);
```
- [ ] Executed successfully
- [ ] Returns patients requiring endocrinologist

### Test Query 5: Asthma History
```javascript
const pixel = `Database(database="${dbId}")|Query("<encode>
  SELECT FAMILY_NAME, SPONSOR_NAME 
  FROM DD2792_FORM_SUBMISSIONS 
  WHERE ASTHMA_HAS_HISTORY = TRUE
</encode>")|Collect(10);`;
const result = await runPixel(pixel);
```
- [ ] Executed successfully
- [ ] Returns asthma patients

## Performance Testing

### Response Time Benchmarks
- [ ] Form load time: _______ seconds (target: < 2s)
- [ ] Form submission time: _______ seconds (target: < 3s)
- [ ] Query 10 records: _______ seconds (target: < 1s)
- [ ] Query with text search: _______ seconds (target: < 2s)

### Load Testing
- [ ] Submit 10 forms consecutively
- [ ] All submissions successful
- [ ] No performance degradation
- [ ] Database queries remain fast

## Security Testing

### Input Validation
- [ ] Test SQL injection in text fields:
  - [ ] Input: `'; DROP TABLE DD2792_FORM_SUBMISSIONS; --`
  - [ ] Result: Escaped properly, no SQL execution
- [ ] Test XSS in text fields:
  - [ ] Input: `<script>alert('XSS')</script>`
  - [ ] Result: Rendered as text, no script execution
- [ ] Test special characters:
  - [ ] Input: `O'Brien`, `"Test"`, `Test & Co.`
  - [ ] Result: Saved and retrieved correctly

### Access Control
- [ ] Anonymous users cannot access form (if configured)
- [ ] Authenticated users can access form
- [ ] Role-based access working (if configured)

## Browser Compatibility

### Chrome
- [ ] Form loads correctly
- [ ] All features functional
- [ ] No console errors

### Firefox
- [ ] Form loads correctly
- [ ] All features functional
- [ ] No console errors

### Safari
- [ ] Form loads correctly
- [ ] All features functional
- [ ] No console errors

### Edge
- [ ] Form loads correctly
- [ ] All features functional
- [ ] No console errors

## Mobile Testing (Optional)

### Responsive Design
- [ ] Form displays correctly on tablet (768px)
- [ ] Form displays correctly on mobile (375px)
- [ ] All fields accessible on mobile
- [ ] Scrolling works smoothly

## Documentation

### User Documentation
- [ ] README.md reviewed and accurate
- [ ] CONFIGURATION.md reviewed and accurate
- [ ] TEST_DATA.md available for testing
- [ ] Sample queries documented

### Technical Documentation
- [ ] Python code documented (docstrings)
- [ ] JavaScript code commented
- [ ] Database schema documented
- [ ] Configuration variables documented

## Training

### End User Training
- [ ] Form usage guide provided
- [ ] Required vs optional fields explained
- [ ] Multi-select checkbox usage explained
- [ ] Conditional fields explained
- [ ] Form submission process explained

### Administrator Training
- [ ] Database query examples provided
- [ ] MCP tool usage explained
- [ ] Configuration changes documented
- [ ] Troubleshooting guide provided

## Go-Live Checklist

### Final Verification
- [ ] All integration tests passed
- [ ] All query tests passed
- [ ] Performance benchmarks met
- [ ] Security testing completed
- [ ] Browser compatibility verified
- [ ] Test data loaded and verified

### Backup Plan
- [ ] Database backup created
- [ ] Application files backed up
- [ ] Configuration documented
- [ ] Rollback procedure documented

### Monitoring Setup
- [ ] Error logging enabled
- [ ] Performance monitoring configured
- [ ] Database health checks scheduled
- [ ] Alert notifications configured

### Communication
- [ ] Stakeholders notified of go-live date: _______________
- [ ] Users notified of new application
- [ ] Support contact information shared: _______________
- [ ] Training sessions scheduled: _______________

## Post-Deployment

### Day 1 Activities
- [ ] Monitor error logs for issues
- [ ] Check submission success rate
- [ ] Verify database performance
- [ ] Collect user feedback
- [ ] Document any issues encountered

### Week 1 Activities
- [ ] Review submission volume
- [ ] Analyze query performance
- [ ] Address any reported issues
- [ ] Collect additional user feedback
- [ ] Schedule any needed updates

### Month 1 Activities
- [ ] Analyze usage patterns
- [ ] Review performance metrics
- [ ] Plan enhancements based on feedback
- [ ] Update documentation as needed
- [ ] Train additional users if needed

## Issue Resolution

### Common Issues Log

| Issue | Date | Resolution | Status |
|-------|------|------------|--------|
| | | | |
| | | | |
| | | | |

### Support Contacts

- **SEMOSS Administrator**: _______________
- **Database Administrator**: _______________
- **Application Developer**: _______________
- **End User Support**: _______________

## Sign-Off

### Deployment Team

- [ ] **Developer**: _________________ Date: _______
- [ ] **Database Admin**: _________________ Date: _______
- [ ] **QA Tester**: _________________ Date: _______
- [ ] **SEMOSS Admin**: _________________ Date: _______

### Stakeholders

- [ ] **Project Manager**: _________________ Date: _______
- [ ] **Clinical Lead**: _________________ Date: _______
- [ ] **IT Director**: _________________ Date: _______

---

## Deployment Complete! 🎉

**Application URL**: _______________________
**Database ID**: _______________________
**Deployment Date**: _______________________
**Version**: 1.0.0

Thank you for using the DD2792 Form Application deployment checklist.
