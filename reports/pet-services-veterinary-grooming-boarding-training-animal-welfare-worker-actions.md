# Pet Services, Veterinary-Adjacent Care, Grooming, Boarding, Training, And Animal-Welfare Worker Actions

Batch 87 completed: `2026-06-10T06:46:56Z`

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

- CDC Healthy Pets, Healthy People: https://www.cdc.gov/healthy-pets/
- CDC Rabies: https://www.cdc.gov/rabies/
- CDC Pet Food Safety: https://www.cdc.gov/healthy-pets/about/pet-food-safety.html
- USDA APHIS Pet Travel: https://www.aphis.usda.gov/pet-travel
- USDA APHIS Animal Welfare: https://www.aphis.usda.gov/animal-welfare
- USDA APHIS Attending Veterinarian: https://www.aphis.usda.gov/animal-welfare/attending-veterinarian
- FDA Animal and Veterinary: https://www.fda.gov/animal-veterinary
- FDA Animal Drugs: https://www.fda.gov/animal-veterinary/products/animal-drugs
- FDA Animal Food and Feeds: https://www.fda.gov/animal-veterinary/animal-food-feeds
- FDA Pet Food: https://www.fda.gov/animal-veterinary/animal-food-feeds/pet-food
- AVMA Pet Vaccinations: https://www.avma.org/resources-tools/pet-owners/petcare/vaccinations
- AVMA Microchipping Animals: https://www.avma.org/resources-tools/pet-owners/petcare/microchipping-animals
- AVMA Traveling With Your Pet FAQ: https://www.avma.org/resources-tools/pet-owners/petcare/traveling-your-pet-faq
- AVMA Animal Welfare Principles: https://www.avma.org/resources-tools/avma-policies/animal-welfare-principles
- ADA Requirements: Service Animals: https://www.ada.gov/resources/service-animals-2010-requirements/
- DOT Service Animals: https://www.transportation.gov/individuals/aviation-consumer-protection/service-animals
- EPA Protecting Pets from Fleas and Ticks: https://www.epa.gov/safepestcontrol/protecting-pets-fleas-and-ticks
- Square Bookings API: https://developer.squareup.com/reference/square/bookings-api
- Square Customers API: https://developer.squareup.com/reference/square/customers-api
- Square Orders API: https://developer.squareup.com/reference/square/orders-api
- Square Catalog API: https://developer.squareup.com/reference/square/catalog-api
- Stripe Subscriptions Overview: https://docs.stripe.com/billing/subscriptions/overview
- Stripe Invoicing Overview: https://docs.stripe.com/invoicing/overview
- Google Calendar Events API: https://developers.google.com/workspace/calendar/api/v3/reference/events
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- OSHA Hazard Communication: https://www.osha.gov/hazcom
- OSHA Personal Protective Equipment: https://www.osha.gov/personal-protective-equipment
- OSHA Recordkeeping: https://www.osha.gov/recordkeeping
- FEMA Ready Business: https://www.ready.gov/business
- Ready.gov Power Outages: https://www.ready.gov/power-outages

## New Actions

- `petservices.client_pet_profile_vaccination_packet` (49/50): Create pet profiles with owner, species/breed, vaccination note, veterinarian contact, handling flags, privacy scope, and review receipt.
- `petservices.appointment_booking_care_instruction_packet` (49/50): Book pet-service appointments with service, pet, owner, provider, care instructions, pickup/dropoff window, reminder consent, and receipt.
- `petservices.consent_liability_waiver_packet` (49/50): Collect owner consent and waiver packet with service scope, animal handling risks, emergency authority, data scope, and signature receipt.
- `petservices.pet_medication_feeding_instruction_packet` (50/50): Track pet medication and feeding instructions with owner authorization, dose/frequency, storage, food safety caveat, staff handoff, and escalation receipt.
- `petservices.incident_bite_scratch_exposure_packet` (50/50): Document pet incidents with bite/scratch/exposure details, owner/staff, wound response, rabies caveat, notification, and follow-up receipt.
- `petservices.lost_pet_microchip_contact_packet` (48/50): Coordinate lost-pet recovery with microchip/contact record, sighting/location, authorized owner contact, privacy caveat, notification, and case receipt.
- `petservices.subscription_package_billing_packet` (48/50): Validate pet-service packages or subscriptions with service credits, renewal terms, pet eligibility, invoice/payment state, cancellation path, and receipt.
- `grooming.coat_skin_condition_intake_packet` (49/50): Capture grooming intake with coat condition, skin sensitivity, parasite concern, behavior flag, owner instructions, welfare caveat, and review receipt.
- `grooming.shampoo_topical_product_safety_packet` (48/50): Review grooming products with label/SDS, intended pet use, species/age caveat, topical pesticide warning, PPE, and owner disclosure receipt.
- `grooming.restraint_handling_stress_packet` (49/50): Review grooming handling with pet behavior, restraint method, stress signs, staff assignment, stop/escalation rule, and welfare receipt.
- `grooming.injury_burn_cut_report_packet` (49/50): Record grooming injuries with pet, owner, staff, tool/product, injury type, first aid, owner notification, vet referral caveat, and receipt.
- `boarding.vaccination_boarding_eligibility_packet` (50/50): Confirm boarding eligibility with pet profile, vaccination note, health/behavior flag, reservation dates, isolation caveat, and approval receipt.
- `boarding.kennel_run_assignment_cleaning_packet` (48/50): Assign kennels or runs with pet size/behavior, cleaning/disinfection state, occupancy, temperature/outage caveat, staff owner, and receipt.
- `boarding.feed_medication_observation_log_packet` (50/50): Log boarding feeding, medication, elimination, behavior, appetite, missed dose/meal, owner notice, and escalation receipt.
- `boarding.emergency_veterinary_authorization_packet` (50/50): Prepare emergency veterinary authorization with owner consent, veterinarian contact, spending limit, symptom/incident evidence, transport decision, and receipt.
- `boarding.pickup_release_authorized_person_packet` (49/50): Close boarding pickup with authorized person, identity/contact note, balance state, belongings/medication handoff, pet condition, and release receipt.
- `training.behavior_assessment_risk_packet` (49/50): Assess pet behavior and training risk with triggers, bite history, handling plan, owner goals, humane-method caveat, and trainer approval receipt.
- `training.class_roster_waiver_attendance_packet` (48/50): Manage pet training classes with roster, vaccination note, waiver, capacity, attendance, trainer notes, make-up/credit rule, and receipt.
- `training.service_animal_access_boundary_packet` (50/50): Review service-animal access questions with setting, allowed inquiry boundary, control/behavior issue, travel caveat, privacy scope, and decision receipt.
- `veterinaryadjacent.appointment_medical_record_request_packet` (49/50): Coordinate veterinary-adjacent appointments and record requests with owner consent, pet profile, provider contact, requested records, privacy scope, and receipt.
- `veterinaryadjacent.vaccination_reminder_certificate_packet` (49/50): Send vaccination reminders or certificate checks with pet, owner, due date/source, rabies caveat, contact consent, and follow-up receipt.
- `veterinaryadjacent.prescription_refill_authorization_packet` (50/50): Review pet prescription refill requests with owner, pet, medication, prescriber/veterinarian authorization, dose/frequency, contraindication caveat, and receipt.
- `veterinaryadjacent.pet_travel_health_certificate_packet` (50/50): Assemble pet travel packets with destination, dates, health certificate requirement, rabies/vaccine caveat, accredited vet step, carrier rule, and receipt.
- `animalwelfare.shelter_intake_quarantine_packet` (49/50): Manage shelter intake with animal source, health/behavior triage, quarantine/isolation status, welfare caveat, staff owner, and receipt.
- `animalwelfare.adoption_foster_match_home_packet` (49/50): Review adoption or foster matches with animal profile, adopter/foster application, household fit, behavior/medical caveat, consent, and placement receipt.

## Highest-Fit Candidates

- `boarding.emergency_veterinary_authorization_packet` - Boarding Emergency Veterinary Authorization Packet
- `boarding.feed_medication_observation_log_packet` - Boarding Feed Medication Observation Log Packet
- `boarding.vaccination_boarding_eligibility_packet` - Boarding Vaccination Eligibility Packet
- `petservices.incident_bite_scratch_exposure_packet` - Pet Incident Bite Scratch Exposure Packet
- `petservices.pet_medication_feeding_instruction_packet` - Pet Medication Feeding Instruction Packet
- `training.service_animal_access_boundary_packet` - Service Animal Access Boundary Packet
- `veterinaryadjacent.pet_travel_health_certificate_packet` - Pet Travel Health Certificate Packet
- `veterinaryadjacent.prescription_refill_authorization_packet` - Veterinary-Adjacent Prescription Refill Authorization Packet
- `animalwelfare.adoption_foster_match_home_packet` - Animal Welfare Adoption Foster Match Home Packet
- `animalwelfare.shelter_intake_quarantine_packet` - Animal Welfare Shelter Intake Quarantine Packet
- `boarding.pickup_release_authorized_person_packet` - Boarding Pickup Release Authorized Person Packet
- `grooming.coat_skin_condition_intake_packet` - Grooming Coat Skin Condition Intake Packet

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
