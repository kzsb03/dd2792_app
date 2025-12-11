# DD2792 Test Data

This file contains sample test data for the DD2792 form application.

## Test Case 1: Basic Diabetes Patient

```javascript
const testCase1 = {
  // Demographics
  formPurpose: "Initial Enrollment",
  familyName: "Emily Johnson",
  sponsorName: "Michael Johnson",
  sponsorDodId: "1234567890",
  familyMemberGender: "Female",
  familyMemberDob: "2012-03-15",
  familyMemberDodId: "9876543210",
  familyMemberBenefitsNumber: "BEN123456",
  mailingAddress: "123 Military Base Road\nFort Bragg, NC 28310",
  homePhone: "(910) 555-0123",
  homeEmail: "johnson.family@email.com",
  sponsorBranch: "Army",
  sponsorGrade: "E-7",
  sponsorAssignment: "1st Battalion, 82nd Airborne Division",
  branchOfService: "Active Duty",
  sponsorOfficialEmail: "michael.johnson@army.mil",
  dutyPhone: "(910) 555-0456",
  
  // Diagnosis 1
  diagnosis1Diagnosis: "Type 1 Diabetes Mellitus",
  diagnosis1IcdCode: "E10.9",
  diagnosis1Prognosis: "Good",
  diagnosis1OutpatientVisits: "12",
  diagnosis1ErVisits: "2",
  diagnosis1Hospitalizations: "0",
  diagnosis1IcuAdmissions: "0",
  diagnosis1Medication: "Insulin Aspart (NovoLog), Insulin Glargine (Lantus)",
  diagnosis1Dosage: "NovoLog: 1 unit per 15g carbs, Lantus: 20 units",
  diagnosis1Frequency: "NovoLog: With meals, Lantus: Once daily at bedtime",
  diagnosis1TreatmentPlan: "Continuous glucose monitoring, carbohydrate counting, regular endocrinology follow-up every 3 months, diabetes education, annual eye exams",
  
  // Provider
  providerName: "Dr. Sarah Chen, MD",
  providerSignature: "Sarah Chen",
  providerDate: "2025-12-10",
  
  // Asthma
  asthmaNotApplicable: true,
  
  // Behavioral Health
  behavioralHealthNotApplicable: true,
  
  // Healthcare Required
  healthCareRequired: "ENDOCRINOLOGIST - PEDIATRIC,DIETITIAN,OPHTHALMOLOGIST - PEDIATRIC,PEDIATRICIAN",
  
  // Equipment
  medicalEquipment: "INSULIN PUMP",
  
  // Limitations
  limitations: "Requires access to insulin and glucose monitoring equipment at all times. May need to check blood glucose and administer insulin during school/activities. Risk of hypoglycemia requires ready access to fast-acting glucose."
};
```

## Test Case 2: Asthma Patient with Multiple Conditions

```javascript
const testCase2 = {
  // Demographics
  formPurpose: "Annual Review",
  familyName: "Daniel Martinez",
  sponsorName: "Carlos Martinez",
  sponsorDodId: "2345678901",
  familyMemberGender: "Male",
  familyMemberDob: "2015-08-22",
  familyMemberDodId: "8765432109",
  familyMemberBenefitsNumber: "BEN234567",
  mailingAddress: "456 Naval Station Drive\nSan Diego, CA 92136",
  homePhone: "(619) 555-0789",
  homeEmail: "martinez.family@email.com",
  sponsorBranch: "Navy",
  sponsorGrade: "O-3",
  sponsorAssignment: "USS Theodore Roosevelt (CVN-71)",
  branchOfService: "Active Duty",
  sponsorOfficialEmail: "carlos.martinez@navy.mil",
  dutyPhone: "(619) 555-0321",
  
  // Diagnosis 1
  diagnosis1Diagnosis: "Persistent Asthma, Moderate",
  diagnosis1IcdCode: "J45.41",
  diagnosis1Prognosis: "Fair",
  diagnosis1OutpatientVisits: "8",
  diagnosis1ErVisits: "3",
  diagnosis1Hospitalizations: "1",
  diagnosis1IcuAdmissions: "0",
  diagnosis1Medication: "Fluticasone/Salmeterol (Advair), Albuterol (ProAir)",
  diagnosis1Dosage: "Advair 100/50: 1 puff, Albuterol: 2 puffs as needed",
  diagnosis1Frequency: "Advair: Twice daily, Albuterol: As needed for symptoms",
  diagnosis1TreatmentPlan: "Daily controller medication, rescue inhaler available at all times, peak flow monitoring, pulmonology follow-up every 6 months, asthma action plan in place",
  
  // Diagnosis 2
  diagnosis2Diagnosis: "Allergic Rhinitis",
  diagnosis2IcdCode: "J30.1",
  diagnosis2Prognosis: "Good",
  diagnosis2OutpatientVisits: "4",
  diagnosis2ErVisits: "0",
  diagnosis2Hospitalizations: "0",
  diagnosis2IcuAdmissions: "0",
  diagnosis2Medication: "Cetirizine (Zyrtec), Fluticasone nasal spray (Flonase)",
  diagnosis2Dosage: "Zyrtec: 10mg, Flonase: 2 sprays each nostril",
  diagnosis2Frequency: "Zyrtec: Once daily, Flonase: Once daily",
  diagnosis2TreatmentPlan: "Allergen avoidance, daily antihistamine and nasal steroid, consider allergy testing and immunotherapy",
  
  // Provider
  providerName: "Dr. James Park, MD",
  providerSignature: "James Park",
  providerDate: "2025-12-10",
  
  // Asthma
  asthmaNotApplicable: false,
  asthmaHasHistory: true,
  asthmaTriggers: true,
  asthmaTriggersDetails: "Exercise, cold air, respiratory infections, pollen, dust mites, pet dander",
  asthmaOralSteroids: true,
  asthmaOralSteroidsDetails: "Required oral prednisone 3 times in past year for exacerbations, typical course 5 days at 1mg/kg/day",
  asthmaErVisits: true,
  asthmaErVisitsDetails: "3 ER visits in past 12 months: March 2025 (viral illness trigger), June 2025 (exercise-induced), September 2025 (environmental allergens)",
  asthmaHospitalizations: true,
  asthmaHospitalizationsDetails: "1 hospitalization in June 2025, 2 days duration, required oxygen and continuous albuterol treatments",
  asthmaIcuAdmissions: false,
  
  // Behavioral Health
  behavioralHealthNotApplicable: true,
  
  // Healthcare Required
  healthCareRequired: "PULMONOLOGIST - PEDIATRIC,ALLERGIST / IMMUNOLOGIST,PEDIATRICIAN",
  
  // Equipment
  medicalEquipment: "HOME NEBULIZER",
  
  // Limitations
  limitations: "Activity limitations during high pollen counts or air quality alerts. Cannot participate in strenuous exercise without pre-treatment. Requires access to rescue inhaler at all times. May need to leave class/activities for breathing treatments."
};
```

## Test Case 3: Autism Spectrum with Behavioral Health

```javascript
const testCase3 = {
  // Demographics
  formPurpose: "Update",
  familyName: "Sophia Williams",
  sponsorName: "Jennifer Williams",
  sponsorDodId: "3456789012",
  familyMemberGender: "Female",
  familyMemberDob: "2010-11-05",
  familyMemberDodId: "7654321098",
  familyMemberBenefitsNumber: "BEN345678",
  mailingAddress: "789 Air Force Way\nColorado Springs, CO 80840",
  homePhone: "(719) 555-0456",
  homeEmail: "williams.family@email.com",
  sponsorBranch: "Air Force",
  sponsorGrade: "E-6",
  sponsorAssignment: "50th Space Wing, Schriever AFB",
  branchOfService: "Active Duty",
  sponsorOfficialEmail: "jennifer.williams@spaceforce.mil",
  dutyPhone: "(719) 555-0654",
  
  // Diagnosis 1
  diagnosis1Diagnosis: "Autism Spectrum Disorder, Level 2 (requiring substantial support)",
  diagnosis1IcdCode: "F84.0",
  diagnosis1Prognosis: "Fair",
  diagnosis1OutpatientVisits: "24",
  diagnosis1ErVisits: "1",
  diagnosis1Hospitalizations: "0",
  diagnosis1IcuAdmissions: "0",
  diagnosis1Medication: "Risperidone, Melatonin",
  diagnosis1Dosage: "Risperidone: 0.5mg, Melatonin: 3mg",
  diagnosis1Frequency: "Risperidone: Twice daily, Melatonin: Nightly at bedtime",
  diagnosis1TreatmentPlan: "Applied Behavior Analysis (ABA) therapy 20 hours/week, speech therapy 2x/week, occupational therapy 2x/week, social skills group 1x/week, psychiatry follow-up monthly, developmental pediatrics every 6 months",
  
  // Diagnosis 2
  diagnosis2Diagnosis: "Attention-Deficit/Hyperactivity Disorder (ADHD), Combined Type",
  diagnosis2IcdCode: "F90.2",
  diagnosis2Prognosis: "Good",
  diagnosis2OutpatientVisits: "6",
  diagnosis2ErVisits: "0",
  diagnosis2Hospitalizations: "0",
  diagnosis2IcuAdmissions: "0",
  diagnosis2Medication: "Methylphenidate ER (Concerta)",
  diagnosis2Dosage: "36mg",
  diagnosis2Frequency: "Once daily in morning",
  diagnosis2TreatmentPlan: "Medication management with psychiatry, behavioral interventions, school accommodations (IEP), parent training",
  
  // Provider
  providerName: "Dr. Maria Rodriguez, MD",
  providerSignature: "Maria Rodriguez",
  providerDate: "2025-12-10",
  
  // Asthma
  asthmaNotApplicable: true,
  
  // Behavioral Health
  behavioralHealthNotApplicable: false,
  behavioralHealthHasHistory: true,
  behavioralHealthSuicidalBehaviors: false,
  behavioralHealthSubstanceMisuse: false,
  
  // Healthcare Required
  healthCareRequired: "APPLIED BEHAVIOR ANALYST,BEHAVIOR ANALYST,PSYCHIATRIST - PEDIATRIC,PSYCHOLOGIST - PEDIATRIC,SPEECH AND LANGUAGE PATHOLOGIST,OCCUPATIONAL THERAPIST - PEDIATRIC,PEDIATRICIAN",
  
  // Limitations
  limitations: "Requires substantial support for communication and social interaction. Sensory sensitivities to loud noises, bright lights, and certain textures. Difficulty with transitions and changes in routine. May exhibit self-injurious behaviors or aggressive behaviors when overwhelmed. Requires 1:1 supervision in many settings. Special education services required."
};
```

## Test Case 4: Cerebral Palsy with Multiple Equipment

```javascript
const testCase4 = {
  // Demographics
  formPurpose: "Annual Review",
  familyName: "Nathan Thompson",
  sponsorName: "David Thompson",
  sponsorDodId: "4567890123",
  familyMemberGender: "Male",
  familyMemberDob: "2013-04-18",
  familyMemberDodId: "6543210987",
  familyMemberBenefitsNumber: "BEN456789",
  mailingAddress: "321 Marine Corps Blvd\nCamp Pendleton, CA 92055",
  homePhone: "(760) 555-0987",
  homeEmail: "thompson.family@email.com",
  sponsorBranch: "Marines",
  sponsorGrade: "E-5",
  sponsorAssignment: "1st Marine Division",
  branchOfService: "Active Duty",
  sponsorOfficialEmail: "david.thompson@marines.mil",
  dutyPhone: "(760) 555-0321",
  
  // Diagnosis 1
  diagnosis1Diagnosis: "Cerebral Palsy, Spastic Quadriplegic Type",
  diagnosis1IcdCode: "G80.0",
  diagnosis1Prognosis: "Guarded",
  diagnosis1OutpatientVisits: "18",
  diagnosis1ErVisits: "4",
  diagnosis1Hospitalizations: "2",
  diagnosis1IcuAdmissions: "0",
  diagnosis1Medication: "Baclofen, Diazepam, Omeprazole, MiraLAX",
  diagnosis1Dosage: "Baclofen: 10mg, Diazepam: 2mg, Omeprazole: 20mg, MiraLAX: 17g",
  diagnosis1Frequency: "Baclofen: TID, Diazepam: BID PRN spasms, Omeprazole: Daily, MiraLAX: Daily",
  diagnosis1TreatmentPlan: "Physical therapy 3x/week, occupational therapy 3x/week, speech therapy 2x/week, orthopedic surgery follow-up every 6 months, neurology every 6 months, gastroenterology annually, adaptive equipment evaluation yearly",
  
  // Diagnosis 2
  diagnosis2Diagnosis: "Epilepsy, Generalized",
  diagnosis2IcdCode: "G40.309",
  diagnosis2Prognosis: "Fair",
  diagnosis2OutpatientVisits: "6",
  diagnosis2ErVisits: "2",
  diagnosis2Hospitalizations: "1",
  diagnosis2IcuAdmissions: "0",
  diagnosis2Medication: "Levetiracetam (Keppra)",
  diagnosis2Dosage: "500mg",
  diagnosis2Frequency: "Twice daily",
  diagnosis2TreatmentPlan: "Seizure precautions, medication compliance, neurology follow-up every 3 months, EEG monitoring annually, seizure diary documentation",
  
  // Provider
  providerName: "Dr. Lisa Anderson, MD",
  providerSignature: "Lisa Anderson",
  providerDate: "2025-12-10",
  
  // Asthma
  asthmaNotApplicable: true,
  
  // Behavioral Health
  behavioralHealthNotApplicable: true,
  
  // Healthcare Required
  healthCareRequired: "NEUROLOGIST - PEDIATRIC,ORTHOPEDIC SURGEON - PEDIATRIC,GASTROENTEROLOGIST - PEDIATRIC,PHYSICAL THERAPIST,OCCUPATIONAL THERAPIST - PEDIATRIC,SPEECH AND LANGUAGE PATHOLOGIST,PEDIATRICIAN",
  
  // Artificial Openings
  artificialOpenings: "GASTROSTOMY",
  
  // Equipment
  medicalEquipment: "WHEELCHAIR,FEEDING PUMP,SPLINTS/BRACES/ORTHOTICS,HOME NEBULIZER",
  
  // Limitations
  limitations: "Non-ambulatory, requires power wheelchair for mobility. Total assistance required for all activities of daily living. G-tube dependent for nutrition and medication administration. Cannot communicate verbally, uses eye gaze device for communication. Requires specialized transportation. Cannot be left unattended due to seizure risk. Requires positioning changes every 2 hours to prevent pressure sores."
};
```

## Test Case 5: Cardiac Condition with Home Equipment

```javascript
const testCase5 = {
  // Demographics
  formPurpose: "Reassignment",
  familyName: "Isabella Garcia",
  sponsorName: "Miguel Garcia",
  sponsorDodId: "5678901234",
  familyMemberGender: "Female",
  familyMemberDob: "2018-01-30",
  familyMemberDodId: "5432109876",
  familyMemberBenefitsNumber: "BEN567890",
  mailingAddress: "654 Coast Guard Station\nElizabeth City, NC 27909",
  homePhone: "(252) 555-0123",
  homeEmail: "garcia.family@email.com",
  sponsorBranch: "Coast Guard",
  sponsorGrade: "E-4",
  sponsorAssignment: "Coast Guard Air Station Elizabeth City",
  branchOfService: "Active Duty",
  sponsorOfficialEmail: "miguel.garcia@uscg.mil",
  dutyPhone: "(252) 555-0789",
  
  // Diagnosis 1
  diagnosis1Diagnosis: "Hypoplastic Left Heart Syndrome, status post Fontan procedure",
  diagnosis1IcdCode: "Q23.4",
  diagnosis1Prognosis: "Guarded",
  diagnosis1OutpatientVisits: "12",
  diagnosis1ErVisits: "5",
  diagnosis1Hospitalizations: "3",
  diagnosis1IcuAdmissions: "2",
  diagnosis1Medication: "Aspirin, Enalapril, Furosemide, Sildenafil",
  diagnosis1Dosage: "Aspirin: 81mg, Enalapril: 2.5mg, Furosemide: 20mg, Sildenafil: 20mg",
  diagnosis1Frequency: "Aspirin: Daily, Enalapril: BID, Furosemide: Daily, Sildenafil: TID",
  diagnosis1TreatmentPlan: "Cardiology follow-up every 3 months, echocardiograms every 6 months, cardiac catheterization annually, oxygen saturation monitoring at home, activity restrictions, bacterial endocarditis prophylaxis for dental procedures",
  
  // Provider
  providerName: "Dr. Robert Kim, MD",
  providerSignature: "Robert Kim",
  providerDate: "2025-12-10",
  
  // Asthma
  asthmaNotApplicable: true,
  
  // Behavioral Health
  behavioralHealthNotApplicable: true,
  
  // Healthcare Required
  healthCareRequired: "CARDIOLOGIST - PEDIATRIC,PEDIATRICIAN",
  
  // Equipment
  medicalEquipment: "HOME OXYGEN THERAPY,PACEMAKER",
  
  // Limitations
  limitations: "Activity restrictions - no strenuous exercise, no contact sports. Requires oxygen supplementation with activity and during sleep (1-2 L/min). At high risk for arrhythmias and sudden cardiac death. Requires antibiotic prophylaxis before dental work. Cyanotic at baseline (O2 sat 85-90%). Fatigue limits participation in typical childhood activities. Requires immediate medical attention for fever >101°F."
};
```

## Bulk Test Data for Database Population

```javascript
const bulkTestData = [
  testCase1,
  testCase2,
  testCase3,
  testCase4,
  testCase5
];

// Function to submit all test cases
const submitAllTestCases = async () => {
  const results = [];
  
  for (let i = 0; i < bulkTestData.length; i++) {
    const testCase = bulkTestData[i];
    
    try {
      // Submit via form or MCP
      const result = await submitForm(testCase);
      results.push({
        case: i + 1,
        name: testCase.familyName,
        success: true,
        result: result
      });
      
      console.log(`✓ Test Case ${i + 1} submitted: ${testCase.familyName}`);
    } catch (error) {
      results.push({
        case: i + 1,
        name: testCase.familyName,
        success: false,
        error: error.message
      });
      
      console.error(`✗ Test Case ${i + 1} failed: ${testCase.familyName}`, error);
    }
    
    // Add delay between submissions
    await new Promise(resolve => setTimeout(resolve, 1000));
  }
  
  return results;
};
```

## Quick Test Queries

After submitting test data, verify with these queries:

```sql
-- Count total submissions
SELECT COUNT(*) as total_submissions FROM DD2792_FORM_SUBMISSIONS;

-- List all test patients
SELECT ID, FAMILY_NAME, SPONSOR_NAME, DATE_CREATED 
FROM DD2792_FORM_SUBMISSIONS 
ORDER BY DATE_CREATED DESC;

-- Check healthcare services distribution
SELECT HEALTH_CARE_REQUIRED, COUNT(*) as count
FROM DD2792_FORM_SUBMISSIONS
WHERE HEALTH_CARE_REQUIRED IS NOT NULL
GROUP BY HEALTH_CARE_REQUIRED;

-- Check equipment usage
SELECT MEDICAL_EQUIPMENT, COUNT(*) as count
FROM DD2792_FORM_SUBMISSIONS
WHERE MEDICAL_EQUIPMENT IS NOT NULL AND MEDICAL_EQUIPMENT != ''
GROUP BY MEDICAL_EQUIPMENT;

-- Asthma history summary
SELECT 
  COUNT(*) as total_with_asthma,
  SUM(CASE WHEN ASTHMA_ER_VISITS THEN 1 ELSE 0 END) as with_er_visits,
  SUM(CASE WHEN ASTHMA_HOSPITALIZATIONS THEN 1 ELSE 0 END) as with_hospitalizations
FROM DD2792_FORM_SUBMISSIONS
WHERE ASTHMA_HAS_HISTORY = TRUE;
```

## Testing Checklist

- [ ] Test Case 1: Basic diabetes patient submitted successfully
- [ ] Test Case 2: Asthma patient with detailed history submitted
- [ ] Test Case 3: Autism/ADHD patient with behavioral health submitted
- [ ] Test Case 4: Complex patient with G-tube and wheelchair submitted
- [ ] Test Case 5: Cardiac patient with home oxygen submitted
- [ ] All required fields validated properly
- [ ] Optional fields save correctly as NULL
- [ ] Multi-select checkboxes save as comma-separated strings
- [ ] Boolean fields save as TRUE/FALSE
- [ ] Detail fields show/hide based on parent checkbox
- [ ] Form reset clears all fields
- [ ] Success message displays after submission
- [ ] Database queries return correct results
- [ ] MCP tools execute without errors
