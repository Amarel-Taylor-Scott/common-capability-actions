#!/usr/bin/env python3
"""Append Batch 87 pet services, veterinary-adjacent, grooming, boarding, training, and animal-welfare actions."""

from __future__ import annotations

import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
BATCH = 87
SLICE = "pet services, veterinary-adjacent care, grooming, boarding, training, and animal welfare workflows"
NEXT_SLICE = "automotive services, repair shops, dealerships, fleet maintenance, inspection, and roadside workflows"

SCORE_FIELDS = [
    "frequency",
    "contract_clarity",
    "determinism",
    "token_savings",
    "runtime_portability",
    "evaluation_clarity",
    "safety_governance_need",
    "revenue_potential",
    "open_source_availability",
    "demoability",
]

ALLOWED_CATEGORIES = {
    "data_ingestion", "document_conversion", "document_decomposition", "structured_extraction", "web_extraction",
    "browser_automation", "api_connector", "data_validation", "context_verification", "context_freshness",
    "search_retrieval", "rag_ingestion", "embeddings_indexing", "compression_context_budgeting", "code_intelligence",
    "devops_sre", "security_compliance", "finance_accounting", "hr_payroll", "customer_support",
    "sales_marketing_ops", "logistics_trade_customs", "healthcare_admin", "legal_ops", "agent_memory_state",
    "agent_sandbox_environment", "benchmark_eval_harness", "workflow_orchestration", "notification_alerting",
    "human_approval_review",
}

SOURCES = [
    ("cdc.healthy_pets", "CDC Healthy Pets, Healthy People", "https://www.cdc.gov/healthy-pets/", "CDC", "Official CDC context for healthy pet ownership, zoonotic disease prevention, and safe pet handling."),
    ("cdc.rabies", "CDC Rabies", "https://www.cdc.gov/rabies/", "CDC", "Official CDC context for rabies prevention, exposure response, and public-health caveats."),
    ("cdc.pet_food_safety", "CDC Pet Food Safety", "https://www.cdc.gov/healthy-pets/about/pet-food-safety.html", "CDC", "Official CDC context for safe pet food and treat handling."),
    ("aphis.pet_travel", "USDA APHIS Pet Travel", "https://www.aphis.usda.gov/pet-travel", "USDA APHIS", "Official USDA APHIS context for pet travel requirements and health certificates."),
    ("aphis.animal_welfare", "USDA APHIS Animal Welfare", "https://www.aphis.usda.gov/animal-welfare", "USDA APHIS", "Official USDA APHIS context for animal welfare programs and regulated care settings."),
    ("aphis.attending_veterinarian", "USDA APHIS Attending Veterinarian", "https://www.aphis.usda.gov/animal-welfare/attending-veterinarian", "USDA APHIS", "Official USDA APHIS context for attending-veterinarian responsibilities in regulated animal care."),
    ("fda.animal_veterinary", "FDA Animal and Veterinary", "https://www.fda.gov/animal-veterinary", "FDA", "Official FDA Center for Veterinary Medicine context for animal drugs, food, devices, safety, and health."),
    ("fda.animal_drugs", "FDA Animal Drugs", "https://www.fda.gov/animal-veterinary/products/animal-drugs", "FDA", "Official FDA context for animal-drug products and veterinary medication safety."),
    ("fda.animal_food_feeds", "FDA Animal Food and Feeds", "https://www.fda.gov/animal-veterinary/animal-food-feeds", "FDA", "Official FDA context for animal food, feeds, and pet-food safety."),
    ("fda.pet_food", "FDA Pet Food", "https://www.fda.gov/animal-veterinary/animal-food-feeds/pet-food", "FDA", "Official FDA context for pet food safety and labeling-adjacent pet-food information."),
    ("avma.pet_vaccinations", "AVMA Pet Vaccinations", "https://www.avma.org/resources-tools/pet-owners/petcare/vaccinations", "AVMA", "AVMA pet-owner context for vaccination discussions and veterinary-care coordination."),
    ("avma.microchipping_animals", "AVMA Microchipping Animals", "https://www.avma.org/resources-tools/pet-owners/petcare/microchipping-animals", "AVMA", "AVMA pet-owner context for microchips, registration, and lost-pet identification."),
    ("avma.traveling_with_pet", "AVMA Traveling With Your Pet FAQ", "https://www.avma.org/resources-tools/pet-owners/petcare/traveling-your-pet-faq", "AVMA", "AVMA pet-owner context for pet travel planning and veterinary preparation."),
    ("avma.animal_welfare_principles", "AVMA Animal Welfare Principles", "https://www.avma.org/resources-tools/avma-policies/animal-welfare-principles", "AVMA", "AVMA policy context for animal welfare principles and humane-care expectations."),
    ("ada.service_animals_requirements", "ADA Requirements: Service Animals", "https://www.ada.gov/resources/service-animals-2010-requirements/", "U.S. Department of Justice", "Official ADA.gov context for service-animal requirements in public accommodations."),
    ("dot.service_animals", "DOT Service Animals", "https://www.transportation.gov/individuals/aviation-consumer-protection/service-animals", "U.S. Department of Transportation", "Official DOT aviation consumer-protection context for service animals."),
    ("epa.pet_flea_tick_pesticides", "EPA Protecting Pets from Fleas and Ticks", "https://www.epa.gov/safepestcontrol/protecting-pets-fleas-and-ticks", "EPA", "Official EPA context for pet flea/tick pesticide product handling and safety caveats."),
    ("square.bookings_api", "Square Bookings API", "https://developer.squareup.com/reference/square/bookings-api", "Square", "Official Square API context for appointments, bookings, team members, services, and availability."),
    ("square.customers_api", "Square Customers API", "https://developer.squareup.com/reference/square/customers-api", "Square", "Official Square API context for client, guardian, and household customer records."),
    ("square.orders", "Square Orders API", "https://developer.squareup.com/reference/square/orders-api", "Square", "Official Square API context for service orders, fees, line items, and fulfillment-adjacent records."),
    ("square.catalog", "Square Catalog API", "https://developer.squareup.com/reference/square/catalog-api", "Square", "Official Square API context for service catalogs, packages, add-ons, and product records."),
    ("stripe.subscriptions", "Stripe Subscriptions Overview", "https://docs.stripe.com/billing/subscriptions/overview", "Stripe", "Official Stripe context for recurring billing and package/subscription memberships."),
    ("stripe.invoicing", "Stripe Invoicing Overview", "https://docs.stripe.com/invoicing/overview", "Stripe", "Official Stripe context for invoices, payment collection, and invoice lifecycle."),
    ("google.calendar.events", "Google Calendar Events API", "https://developers.google.com/workspace/calendar/api/v3/reference/events", "Google", "Official Google Calendar API context for appointments, classes, rosters, recurrence, and event state."),
    ("twilio.messaging_compliance", "Twilio Messaging Compliance", "https://www.twilio.com/docs/messaging/compliance", "Twilio", "Official Twilio context for compliant owner notifications and messaging consent."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and data-boundary controls."),
    ("osha.hazcom", "OSHA Hazard Communication", "https://www.osha.gov/hazcom", "OSHA", "Official OSHA context for hazard communication, labels, and safety data sheets."),
    ("osha.ppe", "OSHA Personal Protective Equipment", "https://www.osha.gov/personal-protective-equipment", "OSHA", "Official OSHA context for PPE hazard assessment and use."),
    ("osha.recordkeeping", "OSHA Recordkeeping", "https://www.osha.gov/recordkeeping", "OSHA", "Official OSHA context for work-related injury and illness recordkeeping."),
    ("fema.ready_business", "FEMA Ready Business", "https://www.ready.gov/business", "FEMA", "Official Ready Business context for continuity and preparedness planning."),
    ("ready.power_outages", "Ready.gov Power Outages", "https://www.ready.gov/power-outages", "Ready.gov", "Official Ready.gov context for power outage preparedness and response."),
]

URLS = {sid: url for sid, _, url, _, _ in SOURCES}


def score(total: int) -> dict[str, int]:
    values = [5] * 10
    for index in range(max(0, 50 - total)):
        values[-1 - index] = 4
    return dict(zip(SCORE_FIELDS, values))


def contract(action_id: str, suffix: str) -> str:
    return "".join(word.capitalize() for word in re.split(r"[._-]+", action_id)) + suffix + ".v1"


def read_json(path: Path, default: object) -> object:
    return json.loads(path.read_text()) if path.exists() else default


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n")


def src(*ids: str) -> list[str]:
    return [URLS[source_id] for source_id in ids]


def source_entries() -> list[dict[str, object]]:
    return [
        {"source_id": sid, "title": title, "url": url, "publisher": publisher, "source_type": "official_docs", "notes": notes}
        for sid, title, url, publisher, notes in SOURCES
    ]


def make_action(spec: dict[str, object]) -> dict[str, object]:
    action_id = str(spec["id"])
    return {
        "action_id": action_id,
        "display_name": str(spec["name"]),
        "category": str(spec["cat"]),
        "one_liner": str(spec["one"]),
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["HTTP API", "MCP tool", "webhook", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_pet_service_veterinary_adjacent_animal_welfare_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_pet_service_veterinary_adjacent_or_animal_welfare_decision_to_human_review")),
        "success_criteria": list(spec.get("success", [
            "source_handles_recorded",
            "owner_pet_service_animal_or_roster_scope_recorded",
            "consent_safety_health_payment_or_welfare_boundary_recorded",
            "review_status_recorded",
        ])),
        "idempotency_strategy": str(spec.get("idem", "tenant + owner_pet_service_roster_medication_trip_or_case_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_pet_service_veterinary_adjacent_animal_welfare_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_pet_service_veterinary_adjacent_or_animal_welfare_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "complete_pet_service_veterinary_adjacent_or_animal_welfare_action_without_owner_consent_source_scope_and_reviewer_receipts",
                "expose_owner_pet_health_payment_location_or_case_data_without_authorized_recipient_review",
                "treat_unreviewed_pet_service_veterinary_adjacent_or_animal_welfare_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", [
            "source_hash",
            "owner_pet_service_animal_roster_medication_trip_or_case_ref",
            "policy_version",
            "review_status",
            "decision",
        ])),
        "openhubs": list(spec.get("hubs", ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenHardeningHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "petservices.client_pet_profile_vaccination_packet", "name": "Client Pet Profile Vaccination Packet", "cat": "context_verification", "score": 49, "sources": ["avma.pet_vaccinations", "square.customers_api", "nist.privacy_framework"], "one": "Create pet profiles with owner, species/breed, vaccination note, veterinarian contact, handling flags, privacy scope, and review receipt.", "problem": "Agents need owner and vaccination receipts before booking pet services or sharing pet records.", "receipts": ["owner_ref", "pet_ref", "vaccination_status", "veterinarian_contact_status", "decision"]},
    {"id": "petservices.appointment_booking_care_instruction_packet", "name": "Pet Service Appointment Booking Care Instruction Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["square.bookings_api", "google.calendar.events", "twilio.messaging_compliance"], "one": "Book pet-service appointments with service, pet, owner, provider, care instructions, pickup/dropoff window, reminder consent, and receipt.", "problem": "Agents need care-instruction and scheduling receipts before changing calendars or notifying owners.", "receipts": ["booking_ref", "owner_ref", "pet_ref", "care_instruction_status", "decision"]},
    {"id": "petservices.consent_liability_waiver_packet", "name": "Pet Service Consent Liability Waiver Packet", "cat": "legal_ops", "score": 49, "sources": ["square.customers_api", "nist.privacy_framework", "avma.animal_welfare_principles"], "one": "Collect owner consent and waiver packet with service scope, animal handling risks, emergency authority, data scope, and signature receipt.", "problem": "Agents need service-scope and consent receipts before accepting pets into care.", "receipts": ["owner_ref", "pet_ref", "waiver_ref", "emergency_authority_status", "decision"]},
    {"id": "petservices.pet_medication_feeding_instruction_packet", "name": "Pet Medication Feeding Instruction Packet", "cat": "healthcare_admin", "score": 50, "sources": ["fda.animal_drugs", "fda.pet_food", "cdc.pet_food_safety", "nist.privacy_framework"], "one": "Track pet medication and feeding instructions with owner authorization, dose/frequency, storage, food safety caveat, staff handoff, and escalation receipt.", "problem": "Agents need medication and feeding receipts before care handoffs or boarding/grooming closeout.", "receipts": ["owner_ref", "pet_ref", "medication_or_feed_ref", "staff_handoff_status", "decision"]},
    {"id": "petservices.incident_bite_scratch_exposure_packet", "name": "Pet Incident Bite Scratch Exposure Packet", "cat": "notification_alerting", "score": 50, "sources": ["cdc.rabies", "cdc.healthy_pets", "osha.recordkeeping", "nist.privacy_framework"], "one": "Document pet incidents with bite/scratch/exposure details, owner/staff, wound response, rabies caveat, notification, and follow-up receipt.", "problem": "Agents need incident severity and exposure receipts before notifying owners or closing events.", "receipts": ["incident_ref", "owner_ref", "pet_ref", "exposure_review_status", "decision"]},
    {"id": "petservices.lost_pet_microchip_contact_packet", "name": "Lost Pet Microchip Contact Packet", "cat": "notification_alerting", "score": 48, "sources": ["avma.microchipping_animals", "nist.privacy_framework", "twilio.messaging_compliance"], "one": "Coordinate lost-pet recovery with microchip/contact record, sighting/location, authorized owner contact, privacy caveat, notification, and case receipt.", "problem": "Agents need microchip and privacy receipts before contacting owners or sharing lost-pet details.", "receipts": ["pet_ref", "microchip_ref", "owner_contact_status", "case_status", "decision"]},
    {"id": "petservices.subscription_package_billing_packet", "name": "Pet Service Subscription Package Billing Packet", "cat": "finance_accounting", "score": 48, "sources": ["stripe.subscriptions", "stripe.invoicing", "square.orders"], "one": "Validate pet-service packages or subscriptions with service credits, renewal terms, pet eligibility, invoice/payment state, cancellation path, and receipt.", "problem": "Agents need billing receipts before selling, renewing, pausing, or redeeming pet-service packages.", "receipts": ["owner_ref", "pet_ref", "subscription_or_package_ref", "invoice_status", "decision"]},
    {"id": "grooming.coat_skin_condition_intake_packet", "name": "Grooming Coat Skin Condition Intake Packet", "cat": "healthcare_admin", "score": 49, "sources": ["cdc.healthy_pets", "avma.animal_welfare_principles", "nist.privacy_framework"], "one": "Capture grooming intake with coat condition, skin sensitivity, parasite concern, behavior flag, owner instructions, welfare caveat, and review receipt.", "problem": "Agents need grooming intake receipts before selecting services or products.", "receipts": ["owner_ref", "pet_ref", "coat_skin_status", "behavior_flag_status", "decision"]},
    {"id": "grooming.shampoo_topical_product_safety_packet", "name": "Grooming Shampoo Topical Product Safety Packet", "cat": "data_validation", "score": 48, "sources": ["epa.pet_flea_tick_pesticides", "fda.animal_veterinary", "osha.hazcom", "osha.ppe"], "one": "Review grooming products with label/SDS, intended pet use, species/age caveat, topical pesticide warning, PPE, and owner disclosure receipt.", "problem": "Agents need product-safety receipts before applying shampoos, topical products, or flea/tick treatments.", "receipts": ["product_ref", "pet_ref", "label_status", "ppe_status", "decision"]},
    {"id": "grooming.restraint_handling_stress_packet", "name": "Grooming Restraint Handling Stress Packet", "cat": "security_compliance", "score": 49, "sources": ["avma.animal_welfare_principles", "osha.ppe", "cdc.healthy_pets"], "one": "Review grooming handling with pet behavior, restraint method, stress signs, staff assignment, stop/escalation rule, and welfare receipt.", "problem": "Agents need handling-risk receipts before continuing grooming or escalating care.", "receipts": ["pet_ref", "service_ref", "restraint_status", "stress_review_status", "decision"]},
    {"id": "grooming.injury_burn_cut_report_packet", "name": "Grooming Injury Burn Cut Report Packet", "cat": "security_compliance", "score": 49, "sources": ["osha.recordkeeping", "avma.animal_welfare_principles", "nist.privacy_framework"], "one": "Record grooming injuries with pet, owner, staff, tool/product, injury type, first aid, owner notification, vet referral caveat, and receipt.", "problem": "Agents need injury and owner-notification receipts before closing grooming incidents.", "receipts": ["incident_ref", "owner_ref", "pet_ref", "notification_status", "decision"]},
    {"id": "boarding.vaccination_boarding_eligibility_packet", "name": "Boarding Vaccination Eligibility Packet", "cat": "security_compliance", "score": 50, "sources": ["avma.pet_vaccinations", "cdc.healthy_pets", "square.customers_api"], "one": "Confirm boarding eligibility with pet profile, vaccination note, health/behavior flag, reservation dates, isolation caveat, and approval receipt.", "problem": "Agents need boarding eligibility receipts before admitting pets to group care.", "receipts": ["reservation_ref", "owner_ref", "pet_ref", "vaccination_status", "decision"]},
    {"id": "boarding.kennel_run_assignment_cleaning_packet", "name": "Boarding Kennel Run Assignment Cleaning Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["cdc.healthy_pets", "osha.hazcom", "fema.ready_business"], "one": "Assign kennels or runs with pet size/behavior, cleaning/disinfection state, occupancy, temperature/outage caveat, staff owner, and receipt.", "problem": "Agents need facility-readiness receipts before assigning boarding spaces.", "receipts": ["kennel_ref", "pet_ref", "cleaning_status", "occupancy_status", "decision"]},
    {"id": "boarding.feed_medication_observation_log_packet", "name": "Boarding Feed Medication Observation Log Packet", "cat": "healthcare_admin", "score": 50, "sources": ["fda.animal_drugs", "cdc.pet_food_safety", "nist.privacy_framework"], "one": "Log boarding feeding, medication, elimination, behavior, appetite, missed dose/meal, owner notice, and escalation receipt.", "problem": "Agents need feed/medication observation receipts before closing daily boarding logs.", "receipts": ["stay_ref", "pet_ref", "feeding_status", "medication_status", "decision"]},
    {"id": "boarding.emergency_veterinary_authorization_packet", "name": "Boarding Emergency Veterinary Authorization Packet", "cat": "human_approval_review", "score": 50, "sources": ["fda.animal_veterinary", "avma.animal_welfare_principles", "nist.privacy_framework"], "one": "Prepare emergency veterinary authorization with owner consent, veterinarian contact, spending limit, symptom/incident evidence, transport decision, and receipt.", "problem": "Agents need emergency authority receipts before arranging veterinary care or transport.", "receipts": ["stay_ref", "owner_ref", "pet_ref", "veterinary_authorization_status", "decision"]},
    {"id": "boarding.pickup_release_authorized_person_packet", "name": "Boarding Pickup Release Authorized Person Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["square.customers_api", "twilio.messaging_compliance", "nist.privacy_framework"], "one": "Close boarding pickup with authorized person, identity/contact note, balance state, belongings/medication handoff, pet condition, and release receipt.", "problem": "Agents need owner/authorized-release receipts before releasing boarded pets.", "receipts": ["stay_ref", "pet_ref", "release_person_ref", "handoff_status", "decision"]},
    {"id": "training.behavior_assessment_risk_packet", "name": "Training Behavior Assessment Risk Packet", "cat": "human_approval_review", "score": 49, "sources": ["avma.animal_welfare_principles", "cdc.rabies", "nist.privacy_framework"], "one": "Assess pet behavior and training risk with triggers, bite history, handling plan, owner goals, humane-method caveat, and trainer approval receipt.", "problem": "Agents need behavior-risk receipts before joining classes or recommending training plans.", "receipts": ["owner_ref", "pet_ref", "behavior_assessment_ref", "risk_status", "decision"]},
    {"id": "training.class_roster_waiver_attendance_packet", "name": "Training Class Roster Waiver Attendance Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["square.bookings_api", "google.calendar.events", "avma.pet_vaccinations"], "one": "Manage pet training classes with roster, vaccination note, waiver, capacity, attendance, trainer notes, make-up/credit rule, and receipt.", "problem": "Agents need roster and waiver receipts before marking training classes complete.", "receipts": ["class_ref", "trainer_ref", "pet_ref", "attendance_status", "decision"]},
    {"id": "training.service_animal_access_boundary_packet", "name": "Service Animal Access Boundary Packet", "cat": "legal_ops", "score": 50, "sources": ["ada.service_animals_requirements", "dot.service_animals", "nist.privacy_framework"], "one": "Review service-animal access questions with setting, allowed inquiry boundary, control/behavior issue, travel caveat, privacy scope, and decision receipt.", "problem": "Agents need legal-boundary receipts before drafting service-animal responses or access policies.", "receipts": ["setting_ref", "request_ref", "inquiry_boundary_status", "access_decision_status", "decision"]},
    {"id": "veterinaryadjacent.appointment_medical_record_request_packet", "name": "Veterinary-Adjacent Appointment Medical Record Request Packet", "cat": "healthcare_admin", "score": 49, "sources": ["fda.animal_veterinary", "square.bookings_api", "nist.privacy_framework"], "one": "Coordinate veterinary-adjacent appointments and record requests with owner consent, pet profile, provider contact, requested records, privacy scope, and receipt.", "problem": "Agents need owner authorization receipts before requesting or routing pet health records.", "receipts": ["owner_ref", "pet_ref", "provider_ref", "record_request_status", "decision"]},
    {"id": "veterinaryadjacent.vaccination_reminder_certificate_packet", "name": "Veterinary-Adjacent Vaccination Reminder Certificate Packet", "cat": "notification_alerting", "score": 49, "sources": ["avma.pet_vaccinations", "cdc.rabies", "twilio.messaging_compliance"], "one": "Send vaccination reminders or certificate checks with pet, owner, due date/source, rabies caveat, contact consent, and follow-up receipt.", "problem": "Agents need due-date and messaging receipts before sending vaccine reminders.", "receipts": ["owner_ref", "pet_ref", "vaccination_ref", "notification_status", "decision"]},
    {"id": "veterinaryadjacent.prescription_refill_authorization_packet", "name": "Veterinary-Adjacent Prescription Refill Authorization Packet", "cat": "healthcare_admin", "score": 50, "sources": ["fda.animal_drugs", "fda.animal_veterinary", "nist.privacy_framework"], "one": "Review pet prescription refill requests with owner, pet, medication, prescriber/veterinarian authorization, dose/frequency, contraindication caveat, and receipt.", "problem": "Agents need veterinary authorization receipts before routing or preparing prescription-refill work.", "receipts": ["owner_ref", "pet_ref", "medication_ref", "veterinary_authorization_status", "decision"]},
    {"id": "veterinaryadjacent.pet_travel_health_certificate_packet", "name": "Pet Travel Health Certificate Packet", "cat": "logistics_trade_customs", "score": 50, "sources": ["aphis.pet_travel", "avma.traveling_with_pet", "cdc.rabies"], "one": "Assemble pet travel packets with destination, dates, health certificate requirement, rabies/vaccine caveat, accredited vet step, carrier rule, and receipt.", "problem": "Agents need travel-source receipts before advising on pet travel or certificate workflows.", "receipts": ["owner_ref", "pet_ref", "trip_ref", "health_certificate_status", "decision"]},
    {"id": "animalwelfare.shelter_intake_quarantine_packet", "name": "Animal Welfare Shelter Intake Quarantine Packet", "cat": "security_compliance", "score": 49, "sources": ["aphis.animal_welfare", "cdc.healthy_pets", "avma.animal_welfare_principles"], "one": "Manage shelter intake with animal source, health/behavior triage, quarantine/isolation status, welfare caveat, staff owner, and receipt.", "problem": "Agents need shelter intake receipts before moving animals into shared spaces or programs.", "receipts": ["animal_ref", "intake_ref", "quarantine_status", "triage_status", "decision"]},
    {"id": "animalwelfare.adoption_foster_match_home_packet", "name": "Animal Welfare Adoption Foster Match Home Packet", "cat": "human_approval_review", "score": 49, "sources": ["aphis.animal_welfare", "avma.animal_welfare_principles", "nist.privacy_framework"], "one": "Review adoption or foster matches with animal profile, adopter/foster application, household fit, behavior/medical caveat, consent, and placement receipt.", "problem": "Agents need placement receipts before recommending adoption or foster matches.", "receipts": ["animal_ref", "applicant_ref", "placement_ref", "fit_review_status", "decision"]},
]

QUARANTINE = [
    {"item": "Pet profile, booking, waiver, package, billing, microchip, or lost-pet action completed without owner identity, pet identity, consent, authorized contact, service scope, privacy boundary, and reviewer receipts", "url": URLS["nist.privacy_framework"], "reason": "Pet-service workflows combine owner contact data, location, payment records, and pet identifying information.", "risk": "privacy", "safe_alternative": "Use pet profile/vaccination, appointment/care-instruction, consent/waiver, lost-pet, and package billing packets."},
    {"item": "Medication, feeding, vaccination, boarding eligibility, prescription refill, or emergency veterinary action completed without owner authorization, veterinary/source caveat, dose or certificate evidence, escalation path, and health receipt", "url": URLS["fda.animal_veterinary"], "reason": "Pet health and medication workflows require veterinary authority and owner consent before agents act.", "risk": "unsafe", "safe_alternative": "Use medication/feeding, boarding eligibility, emergency veterinary authorization, vaccination reminder, and prescription refill packets."},
    {"item": "Grooming product, restraint, handling, coat/skin, injury, topical pesticide, or sanitation action completed without product label/SDS, species/age caveat, stress/behavior signal, PPE, owner notice, and incident receipt", "url": URLS["epa.pet_flea_tick_pesticides"], "reason": "Grooming workflows can create chemical, injury, stress, exposure, and welfare risk.", "risk": "unsafe", "safe_alternative": "Use grooming intake, shampoo/topical product safety, restraint/handling/stress, and injury report packets."},
    {"item": "Boarding, kennel assignment, pickup/release, training roster, behavior risk, service-animal, or travel action completed without roster, vaccination/health caveat, authorized release, waiver, behavior plan, legal boundary, destination/source, and approval receipts", "url": URLS["aphis.pet_travel"], "reason": "Boarding, training, access, and travel workflows need clear custody, health, legal, and movement boundaries.", "risk": "unsafe", "safe_alternative": "Use boarding kennel, pickup/release, behavior risk, training roster, service-animal boundary, and pet travel packets."},
    {"item": "Shelter, rescue, adoption, foster, quarantine, animal-welfare, or neglect/referral action completed without animal source, medical/behavior triage, welfare standard caveat, applicant/household review, privacy scope, and human approval receipts", "url": URLS["aphis.animal_welfare"], "reason": "Animal-welfare placement and shelter-intake decisions are high-risk without source-backed triage and approval evidence.", "risk": "unsafe", "safe_alternative": "Use shelter intake/quarantine and adoption/foster match packets."},
]


def validate_specs() -> None:
    invalid = sorted({str(spec["cat"]) for spec in SPECS if str(spec["cat"]) not in ALLOWED_CATEGORIES})
    if invalid:
        raise SystemExit(f"invalid categories: {invalid}")
    missing_sources = sorted({source for spec in SPECS for source in spec["sources"] if source not in URLS})
    if missing_sources:
        raise SystemExit(f"missing source definitions: {missing_sources}")


def actions_from_specs() -> list[dict[str, object]]:
    validate_specs()
    return [make_action(spec) for spec in SPECS]


ACTIONS = actions_from_specs()


def load_actions() -> list[dict[str, object]]:
    return [json.loads(line) for line in (ROOT / "catalog" / "capability-actions.jsonl").read_text().splitlines() if line.strip()]


def write_actions(actions: list[dict[str, object]]) -> None:
    (ROOT / "catalog" / "capability-actions.jsonl").write_text("\n".join(json.dumps(action, sort_keys=True) for action in actions) + "\n")
    with (ROOT / "catalog" / "capability-actions.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["action_id", "display_name", "category", "teleon_fit_score", "primary_runtime", "source_count"])
        writer.writeheader()
        for action in actions:
            writer.writerow({
                "action_id": action["action_id"],
                "display_name": action["display_name"],
                "category": action["category"],
                "teleon_fit_score": action["teleon_fit_score"],
                "primary_runtime": (action.get("runtime_classes") or [""])[0],
                "source_count": len(action.get("source_urls") or []),
            })


def update_sources() -> int:
    path = ROOT / "sources" / "sources.bib.json"
    data = read_json(path, {"schema": "common-capability-actions.sources.v1", "sources": []})
    existing = {source["source_id"] for source in data["sources"]}
    added = 0
    for source in source_entries():
        if source["source_id"] not in existing:
            data["sources"].append(source)
            existing.add(source["source_id"])
            added += 1
    write_json(path, data)

    notes = ROOT / "sources" / "source-notes.md"
    marker = "## Batch 87 - Pet services, veterinary-adjacent care, grooming, boarding, training, and animal welfare workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial and primary sources used for CDC healthy pets, rabies, and pet-food safety; USDA APHIS pet travel, animal welfare, and attending-veterinarian contexts; FDA animal/veterinary, animal drugs, animal food, and pet food; AVMA pet vaccination, microchipping, travel, and welfare contexts; ADA and DOT service-animal contexts; EPA pet flea/tick pesticide safety; and Square, Stripe, Google Calendar, Twilio, NIST, OSHA, FEMA, and Ready.gov operational contexts.\n\n{rows}\n")
    return added


def update_quarantine() -> int:
    path = ROOT / "catalog" / "quarantine.json"
    data = read_json(path, {"schema": "common-capability-actions.quarantine.v1", "items": []})
    existing = {item["item"] for item in data["items"]}
    added = 0
    for item in QUARANTINE:
        if item["item"] not in existing:
            data["items"].append(item)
            existing.add(item["item"])
            added += 1
    write_json(path, data)
    return added


def append_patterns(path: Path, schema: str, key: str, values: list[str]) -> None:
    data = read_json(path, {"schema": schema, key: []})
    existing = set(data.get(key, []))
    for value in values:
        if value not in existing:
            data.setdefault(key, []).append(value)
            existing.add(value)
    write_json(path, data)


def update_pattern_files() -> None:
    patterns = [str(action["display_name"]) for action in ACTIONS]
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["pet-service appointment and owner consent workflow", "grooming product handling and incident workflow", "boarding care log and release workflow", "training behavior-risk and attendance workflow", "animal-welfare intake and placement workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["pet vaccination profile endpoint", "pet medication feeding endpoint", "grooming incident report endpoint", "boarding pickup release endpoint", "pet travel certificate packet endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["boarding daily observation worker", "grooming product safety worker", "lost pet notification worker", "training roster attendance worker", "shelter quarantine placement worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["pet owner consent reviewer", "boarding medication handoff reviewer", "grooming incident caveat reviewer", "service animal access boundary reviewer", "animal welfare placement reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["pet profile MCP tool", "pet booking care-instruction MCP tool", "boarding observation MCP tool", "pet travel certificate MCP tool", "animal welfare placement MCP tool"])
    write_json(ROOT / "catalog" / "pet-services-veterinary-grooming-boarding-training-animal-welfare-patterns.json", {"schema": "common-capability-actions.pet_services_veterinary_grooming_boarding_training_animal_welfare_patterns.v1", "patterns": patterns, "updated_at": NOW})


def top_actions(actions: list[dict[str, object]], count: int, predicate=lambda item: True) -> list[dict[str, object]]:
    return sorted([item for item in actions if predicate(item)], key=lambda item: (-int(item["teleon_fit_score"]), str(item["action_id"])))[:count]


def write_top_reports(actions: list[dict[str, object]]) -> None:
    reports = ROOT / "reports"
    (reports / "top-50-capability-actions.md").write_text("# Top 50 Capability Actions\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['display_name']} ({action['teleon_fit_score']}/50)" for index, action in enumerate(top_actions(actions, 50), 1)) + "\n")
    (reports / "top-20-agent-tools.md").write_text("# Top 20 Agent Tools\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['one_liner']}" for index, action in enumerate(top_actions(actions, 20, lambda item: "MCP tool" in item.get("agent_interfaces", []) or "HTTP API" in item.get("agent_interfaces", [])), 1)) + "\n")
    (reports / "top-20-quick-demos.md").write_text("# Top 20 Quick Demos\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['display_name']} ({', '.join(action.get('runtime_classes', [])[:3])})" for index, action in enumerate(top_actions(actions, 20, lambda item: "local_function" in item.get("runtime_classes", []) or "local_job" in item.get("runtime_classes", []) or "browser_worker" in item.get("runtime_classes", [])), 1)) + "\n")


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "pet-services-veterinary-grooming-boarding-training-animal-welfare-worker-actions.md").write_text(f"""# Pet Services, Veterinary-Adjacent Care, Grooming, Boarding, Training, And Animal-Welfare Worker Actions

Batch 87 completed: `{NOW}`

This slice adds pet profile and vaccination, appointment/care instruction,
consent/waiver, medication/feeding, bite/scratch/exposure incident, lost-pet
microchip contact, package billing, grooming coat/skin intake, shampoo/topical
product safety, restraint/handling stress, grooming injury, boarding
eligibility, kennel assignment, feed/medication observation logs, emergency
veterinary authorization, pickup/release, behavior-risk assessment, training
class roster/waiver/attendance, service-animal access boundaries,
veterinary-adjacent record requests, vaccination reminders, prescription
refill authorization, pet travel health certificates, shelter intake/quarantine,
and adoption/foster match workflows.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Pet-service workflows need owner, pet, vaccination, consent, care
  instruction, package/billing, microchip/contact, and notification receipts.
- Grooming workflows need coat/skin, product label/SDS, species/age caveats,
  restraint/stress, PPE, injury, owner-notice, and welfare receipts.
- Boarding workflows need vaccination eligibility, kennel assignment,
  cleaning, feed/medication logs, emergency veterinary authority, authorized
  pickup, and release receipts.
- Training, service-animal, travel, and animal-welfare workflows need behavior
  risk, waiver/roster, legal-boundary, destination/source, quarantine, adoption
  fit, foster, and placement receipts.

## Honest Gaps

- No package was installed and no CDC, USDA APHIS, FDA, AVMA, ADA, DOT, EPA,
  Square, Stripe, Google Calendar, Twilio, NIST, OSHA, FEMA, Ready.gov, cloud
  resource, paid API, secret, browser, container, pet-service system, grooming
  system, boarding system, training system, shelter/rescue system, veterinary
  system, POS, payment processor, or production animal-care system was executed
  or called by this batch.
- Public official and primary docs were used as source context for candidate
  capability design, not as proof that any pet-service, veterinary, grooming,
  boarding, training, animal-welfare, payment, or notification integration is
  configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "pet-services-veterinary-grooming-boarding-training-animal-welfare.md"
    marker = "## Batch 87 Expansion"
    text = path.read_text() if path.exists() else "# Pet Services / Veterinary / Grooming / Boarding / Training / Animal-Welfare Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Pet-service operations: profiles, vaccinations, bookings, care instructions,
  consent/waivers, medication, feeding, bite/scratch incidents, lost-pet
  microchip contacts, and packages/subscriptions.
- Grooming operations: coat/skin intake, topical product safety, restraint and
  handling stress, injury reports, product label/SDS checks, PPE, and owner
  notification.
- Boarding and training: boarding eligibility, kennel assignment, feed and
  medication logs, emergency veterinary authorization, pickup/release, behavior
  assessment, class roster, waiver, and attendance.
- Veterinary-adjacent and animal welfare: medical record requests, vaccination
  reminders, refill authorization, travel health certificates, service-animal
  access boundaries, shelter intake/quarantine, and adoption/foster matching.

Representative Batch 87 action IDs:

{action_ids}

Primary Batch 87 report:

```text
/home/username/code_projects/common-capability-actions/reports/pet-services-veterinary-grooming-boarding-training-animal-welfare-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: eighty-seven bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 87 added pet services, veterinary-adjacent care, grooming, boarding,
training, and animal-welfare workflow actions. High-fit additions include pet
profile/vaccination packets, appointment/care instructions, consent/waivers,
medication/feeding instructions, bite/scratch/exposure incidents, lost-pet
microchip contact, subscription/package billing, grooming coat/skin intake,
topical product safety, restraint/handling stress, grooming injury reports,
boarding eligibility, kennel assignment, feed/medication observation logs,
emergency veterinary authorization, pickup/release, behavior-risk assessment,
training roster/waiver/attendance, service-animal boundaries,
veterinary-adjacent records, vaccination reminders, prescription refills, pet
travel health certificates, shelter intake/quarantine, and adoption/foster
matching.

Strategic finding:

Teleon should treat pet and animal-care workflows as owner-consent, animal
welfare, health, custody, medication, exposure, travel, placement, legal-boundary,
and payment-boundary work. Agents need owner, pet, staff, provider, service,
medication, product, kennel, class, trip, incident, shelter, applicant, and
source receipts before booking, treating, applying products, boarding,
transporting, releasing, notifying, recommending, billing, or placing animals.

No packages were installed. No CDC, USDA APHIS, FDA, AVMA, ADA, DOT, EPA,
Square, Stripe, Google Calendar, Twilio, NIST, OSHA, FEMA, Ready.gov, cloud,
paid API, secret, browser, container, pet-service system, grooming system,
boarding system, training system, shelter/rescue system, veterinary system, POS,
payment processor, or production animal-care system was used by this batch.
""")


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state.update({
        "current_slice": SLICE,
        "last_batch_completed_at": NOW,
        "last_updated": NOW,
        "current_batch": BATCH,
        "catalog_entries": len(actions),
        "action_count": len(actions),
        "capability_action_count": len(actions),
        "source_count": source_count,
        "quarantine_count": quarantine_count,
        "quarantine_items": quarantine_count,
        "next_slice": NEXT_SLICE,
    })
    focus = [
        "CDC healthy pets, rabies, and pet-food safety; USDA APHIS pet travel, animal welfare, and attending-veterinarian contexts; FDA animal/veterinary, animal drugs, animal food, and pet food; AVMA pet vaccination, microchipping, travel, and welfare contexts; ADA and DOT service-animal contexts; EPA pet flea/tick pesticide safety; and Square, Stripe, Google Calendar, Twilio, NIST, OSHA, FEMA, and Ready.gov operational sources",
        "Pet-service workflows covering profiles, vaccinations, bookings, care instructions, waivers, medications, feeding, incidents, lost-pet contacts, and package billing",
        "Grooming, boarding, training, veterinary-adjacent, and animal-welfare workflows covering product safety, handling stress, injuries, kennel assignment, observation logs, emergency veterinary authorization, pickup/release, behavior risk, service-animal boundaries, travel certificates, shelter intake, and adoption/foster matching",
    ]
    state["batch_87"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/pet-services-veterinary-grooming-boarding-training-animal-welfare-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_87"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 87 - Pet services, veterinary-adjacent care, grooming, boarding, training, and animal welfare workflows"
    text = log_path.read_text() if log_path.exists() else "# Research Log\n"
    if marker not in text:
        log_path.write_text(text.rstrip() + f"""

{marker}

Completed: `{NOW}`

Research slice: {SLICE}.

New actions added: {len(ACTIONS)}.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/pet-services-veterinary-grooming-boarding-training-animal-welfare-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/pet-services-veterinary-grooming-boarding-training-animal-welfare-worker-actions.md`.
- Added `use-cases/pet-services-veterinary-grooming-boarding-training-animal-welfare.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Pet-service workflows need owner, pet, vaccination, consent, care instruction,
  payment, microchip, and notification receipts.
- Grooming workflows need coat/skin, product label/SDS, species/age caveats,
  restraint/stress, PPE, injury, owner-notice, and welfare receipts.
- Boarding workflows need vaccination eligibility, kennel assignment, cleaning,
  observation, emergency veterinary authority, authorized pickup, and release
  receipts.
- Training, service-animal, travel, and welfare workflows need behavior risk,
  waivers, legal boundaries, travel-source evidence, quarantine, adoption fit,
  foster placement, and approval receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No CDC, USDA APHIS, FDA, AVMA, ADA, DOT, EPA, Square, Stripe, Google
  Calendar, Twilio, NIST, OSHA, FEMA, Ready.gov, cloud resource, paid API,
  secret, browser, container, pet-service system, grooming system, boarding
  system, training system, shelter/rescue system, veterinary system, POS,
  payment processor, or production animal-care system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 87" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 87

Completed pet services, veterinary-adjacent care, grooming, boarding, training,
and animal welfare workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/pet-services-veterinary-grooming-boarding-training-animal-welfare-worker-actions.md
```

New high-fit pet-service, veterinary-adjacent, grooming, boarding, training,
and animal-welfare candidates:

- `petservices.client_pet_profile_vaccination_packet`
- `petservices.appointment_booking_care_instruction_packet`
- `petservices.pet_medication_feeding_instruction_packet`
- `petservices.incident_bite_scratch_exposure_packet`
- `petservices.lost_pet_microchip_contact_packet`
- `grooming.coat_skin_condition_intake_packet`
- `grooming.shampoo_topical_product_safety_packet`
- `grooming.restraint_handling_stress_packet`
- `boarding.vaccination_boarding_eligibility_packet`
- `boarding.feed_medication_observation_log_packet`
- `boarding.emergency_veterinary_authorization_packet`
- `boarding.pickup_release_authorized_person_packet`
- `training.behavior_assessment_risk_packet`
- `training.service_animal_access_boundary_packet`
- `veterinaryadjacent.pet_travel_health_certificate_packet`
- `veterinaryadjacent.prescription_refill_authorization_packet`
- `animalwelfare.shelter_intake_quarantine_packet`
- `animalwelfare.adoption_foster_match_home_packet`

Next recommended slice:

```text
{NEXT_SLICE}
```
""")


def main() -> None:
    actions = load_actions()
    canonical = {action["action_id"]: action for action in ACTIONS}
    updated_existing = 0
    for index, existing in enumerate(actions):
        candidate = canonical.get(existing["action_id"])
        if candidate is not None and existing != candidate:
            actions[index] = candidate
            updated_existing += 1

    existing_ids = {action["action_id"] for action in actions}
    new_actions = [action for action in ACTIONS if action["action_id"] not in existing_ids]
    actions.extend(new_actions)
    actions = sorted(actions, key=lambda item: item["action_id"])

    added_sources = update_sources()
    added_quarantine = update_quarantine()
    update_pattern_files()
    write_actions(actions)
    write_top_reports(actions)
    write_batch_report()
    write_quarantine_report()
    write_use_case_page()

    source_count = len(read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})["sources"])
    quarantine_count = len(read_json(ROOT / "catalog" / "quarantine.json", {"items": []})["items"])
    write_executive_summary(actions, quarantine_count, source_count)
    update_state(actions, quarantine_count, source_count)

    print(json.dumps({
        "batch": BATCH,
        "entries": len(actions),
        "sources": source_count,
        "quarantine": quarantine_count,
        "new_actions": len(new_actions),
        "updated_existing": updated_existing,
        "new_sources": added_sources,
        "new_quarantine": added_quarantine,
    }, indent=2))


if __name__ == "__main__":
    main()
