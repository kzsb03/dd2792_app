# DD2792 Quick Reference Guide

Quick reference for common operations in the DD2792 Form application.

## 🚀 Quick Start

### Open the Application
```
URL: https://your-semoss-instance.com/app/YOUR_APP_ID
```

### Required Fields (Minimum to Submit)
1. **Form Purpose** - Select one option
2. **Family Name** - Enter patient name
3. **Sponsor Name** - Enter sponsor name  
4. **Primary Diagnosis** - Describe condition
5. **Provider Name** - Enter provider name

## 📋 Form Sections Quick Guide

### Section 1: Demographics (17 fields)
**Purpose**: Basic information about family member and sponsor
- Form purpose, names, contact info
- Military details (branch, grade, assignment)

### Section 2: Primary Diagnosis (11 fields) ⚠️ REQUIRED
**Purpose**: Main medical condition
- Diagnosis, ICD code, prognosis
- Visit counts, medications, treatment plan

### Section 3: Secondary Diagnosis (11 fields)
**Purpose**: Additional medical condition
- Same fields as primary diagnosis
- Leave blank if not applicable

### Section 4: Provider (3 fields) ⚠️ REQUIRED
**Purpose**: Healthcare provider certification
- Provider name, signature, date

### Section 5: Asthma History (11 fields)
**Purpose**: Detailed asthma information
- Check "Not Applicable" to skip
- Detail fields appear when checkboxes checked

### Section 6: Behavioral Health (5 fields)
**Purpose**: Mental health history
- Check "Not Applicable" to skip
- Sensitive information - handle carefully

### Section 7: Healthcare Required (60+ checkboxes)
**Purpose**: Specialist services needed
- Select all that apply
- Categories: Primary care, specialists, therapists

### Section 8: Equipment & Limitations (25+ checkboxes + text)
**Purpose**: Medical equipment and restrictions
- Artificial openings (7 options)
- Medical equipment (16 options)
- Free-text limitations description

## 🔍 Common Search Queries

### Search by Family Name
```javascript
const pixel = `Database(database="${dbId}")|Query("<encode>
  SELECT * FROM DD2792_FORM_SUBMISSIONS 
  WHERE FAMILY_NAME LIKE '%${searchTerm}%'
  ORDER BY DATE_CREATED DESC
</encode>")|Collect(50);`;
```

### Search by Sponsor DoD ID
```javascript
const pixel = `Database(database="${dbId}")|Query("<encode>
  SELECT * FROM DD2792_FORM_SUBMISSIONS 
  WHERE SPONSOR_DOD_ID = '${dodId}'
</encode>")|Collect(50);`;
```

### Get Recent Submissions (Last 7 Days)
```javascript
const pixel = `Database(database="${dbId}")|Query("<encode>
  SELECT * FROM DD2792_FORM_SUBMISSIONS 
  WHERE DATE_CREATED >= CURRENT_DATE - INTERVAL '7 days'
  ORDER BY DATE_CREATED DESC
</encode>")|Collect(100);`;
```

### Find by Healthcare Service
```javascript
const pixel = `Database(database="${dbId}")|Query("<encode>
  SELECT * FROM DD2792_FORM_SUBMISSIONS 
  WHERE HEALTH_CARE_REQUIRED LIKE '%ENDOCRINOLOGIST%'
</encode>")|Collect(50);`;
```

### Find Asthma Patients
```javascript
const pixel = `Database(database="${dbId}")|Query("<encode>
  SELECT * FROM DD2792_FORM_SUBMISSIONS 
  WHERE ASTHMA_HAS_HISTORY = TRUE
</encode>")|Collect(50);`;
```

## 📊 Common Report Queries

### Count by Branch
```sql
SELECT SPONSOR_BRANCH, COUNT(*) as count
FROM DD2792_FORM_SUBMISSIONS
GROUP BY SPONSOR_BRANCH
ORDER BY count DESC;
```

### Count by Form Purpose
```sql
SELECT FORM_PURPOSE, COUNT(*) as count
FROM DD2792_FORM_SUBMISSIONS
GROUP BY FORM_PURPOSE
ORDER BY count DESC;
```

### Top Healthcare Services
```sql
SELECT HEALTH_CARE_REQUIRED, COUNT(*) as count
FROM DD2792_FORM_SUBMISSIONS
WHERE HEALTH_CARE_REQUIRED IS NOT NULL
GROUP BY HEALTH_CARE_REQUIRED
ORDER BY count DESC
LIMIT 10;
```

### Equipment Usage Summary
```sql
SELECT MEDICAL_EQUIPMENT, COUNT(*) as count
FROM DD2792_FORM_SUBMISSIONS
WHERE MEDICAL_EQUIPMENT IS NOT NULL AND MEDICAL_EQUIPMENT != ''
GROUP BY MEDICAL_EQUIPMENT
ORDER BY count DESC;
```

## 🏥 Healthcare Services Reference

### Common Specialists
- **Endocrinologist** - Diabetes, thyroid, hormones
- **Pulmonologist** - Asthma, breathing disorders
- **Neurologist** - Seizures, CP, developmental delays
- **Cardiologist** - Heart conditions
- **Gastroenterologist** - GI issues, feeding problems
- **Psychiatrist** - Mental health medications
- **Psychologist** - Behavioral therapy, counseling

### Therapy Services
- **Physical Therapy** - Mobility, strength, gross motor
- **Occupational Therapy** - Fine motor, daily living skills
- **Speech Therapy** - Communication, feeding, swallowing
- **Applied Behavior Analysis** - Autism interventions
- **Behavior Analyst** - Behavioral modification

## 🩺 ICD-10 Code Reference

### Common Diagnoses
- **E10.9** - Type 1 Diabetes
- **J45.41** - Moderate Persistent Asthma
- **F84.0** - Autism Spectrum Disorder
- **F90.2** - ADHD, Combined Type
- **G80.0** - Cerebral Palsy, Spastic Quadriplegic
- **G40.309** - Generalized Epilepsy
- **Q23.4** - Hypoplastic Left Heart Syndrome
- **J30.1** - Allergic Rhinitis

## 🏷️ Prognosis Options

1. **Excellent** - Full recovery expected, minimal limitations
2. **Good** - Significant improvement expected, manageable condition
3. **Fair** - Some improvement expected, ongoing care needed
4. **Poor** - Limited improvement, significant ongoing issues
5. **Guarded** - Uncertain outcome, careful monitoring required
6. **Terminal** - Life-threatening, palliative care considerations

## 💊 Medication Frequency Abbreviations

- **QD** / **Daily** - Once per day
- **BID** - Twice per day
- **TID** - Three times per day
- **QID** - Four times per day
- **PRN** - As needed
- **AC** - Before meals
- **PC** - After meals
- **HS** - At bedtime

## 🛠️ Troubleshooting

### Form Won't Submit
1. Check required fields (red asterisks)
2. Look for validation errors
3. Check browser console for errors
4. Try refreshing page

### Data Not Saving
1. Verify database connection
2. Check database ID in code
3. Review SQL syntax for errors
4. Check database permissions

### Checkboxes Not Working
1. Clear browser cache
2. Check JavaScript console
3. Verify class names match code
4. Refresh page completely

### Detail Fields Not Showing
1. Verify parent checkbox is checked
2. Check JavaScript event listeners
3. Clear cache and refresh
4. Check browser console for errors

## 📞 Support Resources

### Documentation
- **README.md** - Complete application documentation
- **CONFIGURATION.md** - Setup and configuration guide
- **TEST_DATA.md** - Sample test cases
- **DEPLOYMENT_CHECKLIST.md** - Deployment steps

### Getting Help
1. Check documentation files
2. Review browser console for errors
3. Test with sample data
4. Contact SEMOSS administrator

## 🎯 Best Practices

### Filling Out Forms
- ✅ Complete all required fields first
- ✅ Use specific, detailed descriptions
- ✅ Include ICD codes when known
- ✅ Estimate visit counts if exact unknown
- ✅ List all medications with dosages
- ✅ Select all applicable healthcare services
- ✅ Describe limitations clearly

### Avoiding Errors
- ❌ Don't use special characters in IDs (stick to letters/numbers/hyphens)
- ❌ Don't submit incomplete forms (fill required fields)
- ❌ Don't skip ICD codes (improves data quality)
- ❌ Don't forget to save before navigating away
- ❌ Don't enter sensitive info in wrong fields

### Data Quality
- ✅ Use standardized abbreviations
- ✅ Verify spelling of medications
- ✅ Double-check DoD IDs
- ✅ Include area codes in phone numbers
- ✅ Use complete addresses
- ✅ Update forms annually or with changes

## 📈 Statistics & Metrics

### Usage Metrics
```sql
-- Submissions per month
SELECT 
  TO_CHAR(DATE_CREATED, 'YYYY-MM') as month,
  COUNT(*) as submissions
FROM DD2792_FORM_SUBMISSIONS
GROUP BY TO_CHAR(DATE_CREATED, 'YYYY-MM')
ORDER BY month DESC;

-- Average fields filled per submission
SELECT 
  AVG(CASE WHEN DIAGNOSIS2_DIAGNOSIS IS NOT NULL THEN 1 ELSE 0 END) * 100 as pct_with_secondary_diagnosis,
  AVG(CASE WHEN ASTHMA_HAS_HISTORY = TRUE THEN 1 ELSE 0 END) * 100 as pct_with_asthma,
  AVG(CASE WHEN MEDICAL_EQUIPMENT IS NOT NULL AND MEDICAL_EQUIPMENT != '' THEN 1 ELSE 0 END) * 100 as pct_with_equipment
FROM DD2792_FORM_SUBMISSIONS;
```

## 🔐 Security Notes

### Protected Information (PHI)
- All data in this form is Protected Health Information
- Handle according to HIPAA regulations
- Limit access to authorized personnel only
- Do not share login credentials
- Log out when finished

### Data Privacy
- Do not screenshot forms with patient data
- Do not email forms without encryption
- Do not discuss patient details in public
- Report security concerns immediately

## 📱 Mobile Usage Tips

### On Tablets
- Form is responsive and usable on tablets
- Use landscape mode for better view
- All features available

### On Phones
- Form works but may require scrolling
- Portrait mode recommended
- Consider using desktop for complex forms

## 🎓 Training Resources

### New Users
1. Review README.md
2. Watch form walkthrough (if available)
3. Practice with TEST_DATA.md examples
4. Submit test form
5. Review submitted data

### Administrators
1. Complete deployment checklist
2. Understand database schema
3. Learn common queries
4. Set up monitoring
5. Plan user training

## 📋 Keyboard Shortcuts

- **Tab** - Move to next field
- **Shift + Tab** - Move to previous field
- **Space** - Toggle checkbox/radio button
- **Enter** - Submit form (when on submit button)
- **Ctrl + R** / **Cmd + R** - Refresh page

## 🌟 Tips & Tricks

### Faster Data Entry
1. Use Tab to move between fields
2. Pre-fill common values
3. Copy/paste medication lists
4. Use consistent abbreviations
5. Save commonly used text as templates

### Better Search Results
1. Use wildcards (%) in LIKE queries
2. Search by date ranges for recent submissions
3. Combine multiple conditions with AND/OR
4. Use UPPER() for case-insensitive searches
5. Index frequently searched fields

### Data Validation
1. Always fill ICD codes when known
2. Double-check spelling of names
3. Verify DoD IDs are correct format
4. Ensure email addresses are valid
5. Confirm dates are in correct format

---

**Quick Links:**
- [Full Documentation](README.md)
- [Configuration Guide](CONFIGURATION.md)
- [Test Data](TEST_DATA.md)
- [Deployment Guide](DEPLOYMENT_CHECKLIST.md)

**Support:** Contact your SEMOSS administrator for assistance.

**Version:** 1.0.0 | **Last Updated:** December 2025
