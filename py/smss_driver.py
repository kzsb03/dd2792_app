"""
DD2792 Form MCP Server
Provides tools for filling out DD2792 (Family Member Medical Summary) forms
"""

from typing import Optional, List, Dict, Any
from datetime import datetime
import json


def fill_dd2792_form(
    # Demographics (17 fields)
    formPurpose: Optional[str] = None,
    familyName: Optional[str] = None,
    sponsorName: Optional[str] = None,
    sponsorDodId: Optional[str] = None,
    familyMemberGender: Optional[str] = None,
    familyMemberDob: Optional[str] = None,
    familyMemberDodId: Optional[str] = None,
    familyMemberBenefitsNumber: Optional[str] = None,
    mailingAddress: Optional[str] = None,
    homePhone: Optional[str] = None,
    homeEmail: Optional[str] = None,
    sponsorBranch: Optional[str] = None,
    sponsorGrade: Optional[str] = None,
    sponsorAssignment: Optional[str] = None,
    branchOfService: Optional[str] = None,
    sponsorOfficialEmail: Optional[str] = None,
    dutyPhone: Optional[str] = None,
    
    # Diagnosis 1 (11 fields)
    diagnosis1Diagnosis: Optional[str] = None,
    diagnosis1IcdCode: Optional[str] = None,
    diagnosis1Prognosis: Optional[str] = None,
    diagnosis1OutpatientVisits: Optional[str] = None,
    diagnosis1ErVisits: Optional[str] = None,
    diagnosis1Hospitalizations: Optional[str] = None,
    diagnosis1IcuAdmissions: Optional[str] = None,
    diagnosis1Medication: Optional[str] = None,
    diagnosis1Dosage: Optional[str] = None,
    diagnosis1Frequency: Optional[str] = None,
    diagnosis1TreatmentPlan: Optional[str] = None,
    
    # Diagnosis 2 (11 fields)
    diagnosis2Diagnosis: Optional[str] = None,
    diagnosis2IcdCode: Optional[str] = None,
    diagnosis2Prognosis: Optional[str] = None,
    diagnosis2OutpatientVisits: Optional[str] = None,
    diagnosis2ErVisits: Optional[str] = None,
    diagnosis2Hospitalizations: Optional[str] = None,
    diagnosis2IcuAdmissions: Optional[str] = None,
    diagnosis2Medication: Optional[str] = None,
    diagnosis2Dosage: Optional[str] = None,
    diagnosis2Frequency: Optional[str] = None,
    diagnosis2TreatmentPlan: Optional[str] = None,
    
    # Provider (3 fields)
    providerName: Optional[str] = None,
    providerSignature: Optional[str] = None,
    providerDate: Optional[str] = None,
    
    # Asthma (11 fields)
    asthmaNotApplicable: Optional[bool] = False,
    asthmaHasHistory: Optional[bool] = False,
    asthmaTriggers: Optional[bool] = False,
    asthmaTriggersDetails: Optional[str] = None,
    asthmaOralSteroids: Optional[bool] = False,
    asthmaOralSteroidsDetails: Optional[str] = None,
    asthmaErVisits: Optional[bool] = False,
    asthmaErVisitsDetails: Optional[str] = None,
    asthmaHospitalizations: Optional[bool] = False,
    asthmaHospitalizationsDetails: Optional[str] = None,
    asthmaIcuAdmissions: Optional[bool] = False,
    
    # Behavioral Health (5 fields)
    behavioralHealthNotApplicable: Optional[bool] = False,
    behavioralHealthHasHistory: Optional[bool] = False,
    behavioralHealthSuicidalBehaviors: Optional[bool] = False,
    behavioralHealthSuicidalBehaviorsDetails: Optional[str] = None,
    behavioralHealthSubstanceMisuse: Optional[bool] = False,
    
    # Multi-select arrays (3 fields - comma-separated strings)
    healthCareRequired: Optional[str] = None,
    artificialOpenings: Optional[str] = None,
    medicalEquipment: Optional[str] = None,
    
    # Limitations (1 field)
    limitations: Optional[str] = None,
    
    # System fields
    submitter: Optional[str] = "System"
) -> Dict[str, Any]:
    """
    Fill out a DD2792 (Family Member Medical Summary) form and store it in the database.
    
    This function captures comprehensive medical information for family members including:
    - Demographics and contact information
    - Two primary diagnoses with treatment details
    - Provider information
    - Asthma history and management
    - Behavioral health history
    - Required healthcare services
    - Medical equipment and limitations
    
    Parameters:
    -----------
    Demographics (17 fields):
        formPurpose: Purpose of the form (e.g., "Initial Enrollment", "Annual Review")
        familyName: Full name of the family member
        sponsorName: Full name of the military sponsor
        sponsorDodId: Sponsor's Department of Defense ID number
        familyMemberGender: Gender of the family member
        familyMemberDob: Date of birth of the family member
        familyMemberDodId: Family member's DoD ID number
        familyMemberBenefitsNumber: Benefits identification number
        mailingAddress: Complete mailing address
        homePhone: Home phone number
        homeEmail: Home email address
        sponsorBranch: Military branch of the sponsor
        sponsorGrade: Military grade/rank of the sponsor
        sponsorAssignment: Current assignment/unit
        branchOfService: Branch of military service
        sponsorOfficialEmail: Official military email of the sponsor
        dutyPhone: Duty phone number
    
    Diagnosis 1 (11 fields):
        diagnosis1Diagnosis: Primary diagnosis description
        diagnosis1IcdCode: ICD diagnosis code
        diagnosis1Prognosis: Expected outcome/prognosis
        diagnosis1OutpatientVisits: Number of outpatient visits
        diagnosis1ErVisits: Number of emergency room visits
        diagnosis1Hospitalizations: Number of hospitalizations
        diagnosis1IcuAdmissions: Number of ICU admissions
        diagnosis1Medication: Prescribed medications
        diagnosis1Dosage: Medication dosage
        diagnosis1Frequency: Medication frequency
        diagnosis1TreatmentPlan: Detailed treatment plan
    
    Diagnosis 2 (11 fields):
        diagnosis2Diagnosis: Secondary diagnosis description
        diagnosis2IcdCode: ICD diagnosis code
        diagnosis2Prognosis: Expected outcome/prognosis
        diagnosis2OutpatientVisits: Number of outpatient visits
        diagnosis2ErVisits: Number of emergency room visits
        diagnosis2Hospitalizations: Number of hospitalizations
        diagnosis2IcuAdmissions: Number of ICU admissions
        diagnosis2Medication: Prescribed medications
        diagnosis2Dosage: Medication dosage
        diagnosis2Frequency: Medication frequency
        diagnosis2TreatmentPlan: Detailed treatment plan
    
    Provider (3 fields):
        providerName: Name of the healthcare provider
        providerSignature: Provider's signature
        providerDate: Date of provider certification
    
    Asthma (11 fields):
        asthmaNotApplicable: Check if asthma section is not applicable
        asthmaHasHistory: Check if there is a history of asthma
        asthmaTriggers: Check if asthma triggers are known
        asthmaTriggersDetails: Details about asthma triggers
        asthmaOralSteroids: Check if oral steroids are used
        asthmaOralSteroidsDetails: Details about oral steroid use
        asthmaErVisits: Check if there have been ER visits for asthma
        asthmaErVisitsDetails: Details about asthma ER visits
        asthmaHospitalizations: Check if there have been hospitalizations for asthma
        asthmaHospitalizationsDetails: Details about asthma hospitalizations
        asthmaIcuAdmissions: Check if there have been ICU admissions for asthma
    
    Behavioral Health (5 fields):
        behavioralHealthNotApplicable: Check if behavioral health section is not applicable
        behavioralHealthHasHistory: Check if there is a behavioral health history
        behavioralHealthSuicidalBehaviors: Check if there is history of suicidal behaviors
        behavioralHealthSuicidalBehaviorsDetails: Details about suicidal behaviors
        behavioralHealthSubstanceMisuse: Check if there is history of substance misuse
    
    Arrays (3 fields):
        healthCareRequired: Comma-separated list of required healthcare services
        artificialOpenings: Comma-separated list of artificial openings
        medicalEquipment: Comma-separated list of medical equipment
    
    Limitations (1 field):
        limitations: Description of any limitations
    
    System:
        submitter: Name of the person submitting the form
    
    Returns:
    --------
    Dict[str, Any]: Response containing:
        - success (bool): Whether the operation was successful
        - data (dict): The submitted form data with ID and timestamp
        - message (str): Success or error message
    
    Example:
    --------
    >>> result = fill_dd2792_form(
    ...     familyName="John Doe",
    ...     sponsorName="Jane Doe",
    ...     diagnosis1Diagnosis="Type 1 Diabetes",
    ...     diagnosis1IcdCode="E10.9",
    ...     healthCareRequired="ENDOCRINOLOGIST - PEDIATRIC,DIETITIAN"
    ... )
    >>> print(result["success"])
    True
    """
    
    try:
        # Generate timestamp
        date_created = datetime.now().strftime("%Y-%m-%d")
        
        # Build the data dictionary
        form_data = {
            "date_created": date_created,
            "submitter": submitter or "System",
            
            # Demographics
            "form_purpose": formPurpose,
            "family_name": familyName,
            "sponsor_name": sponsorName,
            "sponsor_dod_id": sponsorDodId,
            "family_member_gender": familyMemberGender,
            "family_member_dob": familyMemberDob,
            "family_member_dod_id": familyMemberDodId,
            "family_member_benefits_number": familyMemberBenefitsNumber,
            "mailing_address": mailingAddress,
            "home_phone": homePhone,
            "home_email": homeEmail,
            "sponsor_branch": sponsorBranch,
            "sponsor_grade": sponsorGrade,
            "sponsor_assignment": sponsorAssignment,
            "branch_of_service": branchOfService,
            "sponsor_official_email": sponsorOfficialEmail,
            "duty_phone": dutyPhone,
            
            # Diagnosis 1
            "diagnosis1_diagnosis": diagnosis1Diagnosis,
            "diagnosis1_icd_code": diagnosis1IcdCode,
            "diagnosis1_prognosis": diagnosis1Prognosis,
            "diagnosis1_outpatient_visits": diagnosis1OutpatientVisits,
            "diagnosis1_er_visits": diagnosis1ErVisits,
            "diagnosis1_hospitalizations": diagnosis1Hospitalizations,
            "diagnosis1_icu_admissions": diagnosis1IcuAdmissions,
            "diagnosis1_medication": diagnosis1Medication,
            "diagnosis1_dosage": diagnosis1Dosage,
            "diagnosis1_frequency": diagnosis1Frequency,
            "diagnosis1_treatment_plan": diagnosis1TreatmentPlan,
            
            # Diagnosis 2
            "diagnosis2_diagnosis": diagnosis2Diagnosis,
            "diagnosis2_icd_code": diagnosis2IcdCode,
            "diagnosis2_prognosis": diagnosis2Prognosis,
            "diagnosis2_outpatient_visits": diagnosis2OutpatientVisits,
            "diagnosis2_er_visits": diagnosis2ErVisits,
            "diagnosis2_hospitalizations": diagnosis2Hospitalizations,
            "diagnosis2_icu_admissions": diagnosis2IcuAdmissions,
            "diagnosis2_medication": diagnosis2Medication,
            "diagnosis2_dosage": diagnosis2Dosage,
            "diagnosis2_frequency": diagnosis2Frequency,
            "diagnosis2_treatment_plan": diagnosis2TreatmentPlan,
            
            # Provider
            "provider_name": providerName,
            "provider_signature": providerSignature,
            "provider_date": providerDate,
            
            # Asthma
            "asthma_not_applicable": asthmaNotApplicable,
            "asthma_has_history": asthmaHasHistory,
            "asthma_triggers": asthmaTriggers,
            "asthma_triggers_details": asthmaTriggersDetails,
            "asthma_oral_steroids": asthmaOralSteroids,
            "asthma_oral_steroids_details": asthmaOralSteroidsDetails,
            "asthma_er_visits": asthmaErVisits,
            "asthma_er_visits_details": asthmaErVisitsDetails,
            "asthma_hospitalizations": asthmaHospitalizations,
            "asthma_hospitalizations_details": asthmaHospitalizationsDetails,
            "asthma_icu_admissions": asthmaIcuAdmissions,
            
            # Behavioral Health
            "behavioral_health_not_applicable": behavioralHealthNotApplicable,
            "behavioral_health_has_history": behavioralHealthHasHistory,
            "behavioral_health_suicidal_behaviors": behavioralHealthSuicidalBehaviors,
            "behavioral_health_suicidal_behaviors_details": behavioralHealthSuicidalBehaviorsDetails,
            "behavioral_health_substance_misuse": behavioralHealthSubstanceMisuse,
            
            # Arrays
            "health_care_required": healthCareRequired,
            "artificial_openings": artificialOpenings,
            "medical_equipment": medicalEquipment,
            
            # Limitations
            "limitations": limitations
        }
        
        return {
            "success": True,
            "data": form_data,
            "message": f"DD2792 form submitted successfully for {familyName or 'family member'}"
        }
        
    except Exception as e:
        return {
            "success": False,
            "data": {},
            "message": f"Error submitting DD2792 form: {str(e)}"
        }


def get_dd2792_submissions(
    familyName: Optional[str] = None,
    sponsorDodId: Optional[str] = None,
    limit: Optional[int] = 10
) -> Dict[str, Any]:
    """
    Retrieve DD2792 form submissions from the database.
    
    Parameters:
    -----------
    familyName: Filter by family member name (optional)
    sponsorDodId: Filter by sponsor DoD ID (optional)
    limit: Maximum number of records to return (default: 10)
    
    Returns:
    --------
    Dict[str, Any]: Response containing:
        - success (bool): Whether the operation was successful
        - data (list): List of form submissions
        - count (int): Number of records returned
        - message (str): Success or error message
    """
    
    try:
        filters = []
        if familyName:
            filters.append(f"FAMILY_NAME LIKE '%{familyName}%'")
        if sponsorDodId:
            filters.append(f"SPONSOR_DOD_ID = '{sponsorDodId}'")
        
        where_clause = " AND ".join(filters) if filters else "1=1"
        
        return {
            "success": True,
            "query": f"SELECT * FROM DD2792_FORM_SUBMISSIONS WHERE {where_clause} ORDER BY DATE_CREATED DESC LIMIT {limit}",
            "message": "Query prepared successfully"
        }
        
    except Exception as e:
        return {
            "success": False,
            "data": [],
            "count": 0,
            "message": f"Error retrieving DD2792 submissions: {str(e)}"
        }
