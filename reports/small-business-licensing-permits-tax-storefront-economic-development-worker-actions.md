# Small Business Licensing, Permits, Tax Registration, Storefront Compliance, And Economic-Development Worker Actions

Batch 83 completed: `2026-06-10T06:04:50Z`

This slice adds small-business entity/DBA registration, EIN/tax ID setup,
license/permit inventory, BOI reporting status, trademark/name clearance,
state/local tax registration, payroll tax setup, zoning/use/occupancy, tenant
improvement, signage/right-of-way, sidewalk cafe/outdoor dining, fire/life
safety preinspection, health department food permits, corrective-action
reinspection, ADA barrier removal, workplace posters, occupancy/egress,
insurance certificate requirements, emergency preparedness, alcohol/tobacco
permits, professional license rosters, SBDC counseling intake, grant/incentive
eligibility, market-area demographics, and federal contracting registration
workflows.

## Sources

- SBA Register Your Business: https://www.sba.gov/business-guide/launch-your-business/register-your-business
- SBA Apply for Licenses and Permits: https://www.sba.gov/business-guide/launch-your-business/apply-licenses-permits
- SBA Get Federal and State Tax ID Numbers: https://www.sba.gov/business-guide/launch-your-business/get-federal-state-tax-id-numbers
- SBA Stay Legally Compliant: https://www.sba.gov/business-guide/manage-your-business/stay-legally-compliant
- SBA Get Business Insurance: https://www.sba.gov/business-guide/launch-your-business/get-business-insurance
- SBA Local Assistance: https://www.sba.gov/local-assistance
- SBA Federal Contracting: https://www.sba.gov/federal-contracting
- SBA Prepare for Emergencies: https://www.sba.gov/business-guide/manage-your-business/prepare-emergencies
- IRS Employer ID Numbers: https://www.irs.gov/businesses/small-businesses-self-employed/employer-id-numbers
- IRS Business Taxes: https://www.irs.gov/businesses/small-businesses-self-employed/business-taxes
- FinCEN Beneficial Ownership Information: https://www.fincen.gov/boi
- USPTO Trademark Basics: https://www.uspto.gov/trademarks/basics
- USPTO Apply Online: https://www.uspto.gov/trademarks/apply
- DOL Workplace Posters: https://www.dol.gov/general/topics/posters
- DOL Fair Labor Standards Act: https://www.dol.gov/agencies/whd/flsa
- OSHA Recordkeeping: https://www.osha.gov/recordkeeping
- OSHA Slips, Trips, and Falls: https://www.osha.gov/slips-trips-falls
- ADA Title III: https://www.ada.gov/topics/title-iii/
- U.S. Access Board ADA Standards: https://www.access-board.gov/ada/
- International Code Council I-Codes: https://www.iccsafe.org/products-and-services/i-codes/
- NFPA 101 Life Safety Code: https://www.nfpa.org/codes-and-standards/nfpa-101-standard-development/101
- FDA Food Code 2022: https://www.fda.gov/food/fda-food-code/food-code-2022
- FDA Retail Food Protection: https://www.fda.gov/food/retail-food-protection
- FDA Voluntary National Retail Food Regulatory Program Standards: https://www.fda.gov/food/voluntary-national-retail-food-regulatory-program-standards
- TTB Starting a New Business: https://www.ttb.gov/business-central/starting-a-new-business
- Ready Business: https://www.ready.gov/business
- Census Business Builder: https://www.census.gov/data/data-tools/cbb.html
- Census Geocoding Services API: https://geocoding.geo.census.gov/geocoder/Geocoding_Services_API.html
- EDA Funding Programs: https://www.eda.gov/funding/programs
- Grants.gov Search Grants: https://www.grants.gov/search-grants
- SAM.gov Entity Registration: https://sam.gov/content/entity-registration
- SAM.gov Entity Management API: https://open.gsa.gov/api/entity-api/

## New Actions

- `smallbusiness.entity_registration_dba_packet` (49/50): Prepare entity registration and DBA evidence with business name, entity type, jurisdiction, registered agent, BOI caveat, filing status, and approval receipt.
- `smallbusiness.ein_tax_id_registration_packet` (49/50): Coordinate tax ID setup with legal entity, responsible party, federal/state tax ID need, application status, confirmation storage scope, and reviewer approval.
- `smallbusiness.license_permit_inventory_packet` (50/50): Build a license and permit inventory by business activity, location, jurisdiction, expiration, renewal owner, evidence source, and gap status.
- `smallbusiness.boi_reporting_status_packet` (49/50): Track BOI reporting status with reporting company screen, beneficial owner data scope, deadline caveat, filing status, receipt storage, and reviewer decision.
- `smallbusiness.trademark_name_clearance_packet` (48/50): Prepare name and mark evidence with business name, goods/services class caveat, USPTO search result, domain/listing conflicts, filing route, and reviewer note.
- `taxregistration.state_local_tax_registration_packet` (48/50): Map state and local tax registrations with business activity, nexus/location, tax type, account status, filing frequency, due date, and owner receipt.
- `taxregistration.payroll_tax_account_packet` (49/50): Prepare payroll tax and employer setup with employee status, EIN, withholding/account registrations, wage/poster obligations, filing cadence, and approval.
- `permits.zoning_use_occupancy_packet` (49/50): Review site use and occupancy evidence with address, proposed use, zoning/occupancy caveat, accessibility scope, application status, and approval receipt.
- `permits.building_tenant_improvement_packet` (49/50): Coordinate tenant improvements with plans, scope, trade permits, accessibility, contractor/license caveat, inspection milestones, and closeout receipt.
- `permits.signage_right_of_way_packet` (47/50): Prepare signage and right-of-way permits with location, dimensions, illumination, sidewalk/egress impact, landlord approval, jurisdiction status, and closeout.
- `permits.sidewalk_cafe_outdoor_dining_packet` (48/50): Review outdoor dining permits with site plan, tables/seating, pedestrian clearance, food-service scope, season/date, insurance, and approval receipt.
- `inspections.fire_life_safety_preinspection_packet` (50/50): Prepare fire/life-safety preinspection evidence with occupancy, egress, alarms/extinguishers, emergency plan, deficiencies, responsible owner, and recheck.
- `inspections.health_department_food_permit_packet` (50/50): Prepare food permit evidence with menu/process, equipment, water/waste, employee health, allergen/temperature controls, application status, and inspection readiness.
- `inspections.corrective_action_reinspection_packet` (49/50): Track inspection violations with citation, corrective action, owner, due date, evidence/photo/doc, reinspection request, and closure decision.
- `storefront.ada_barrier_removal_packet` (49/50): Assess storefront accessibility barriers with public-accommodation scope, route/entrance/service counter issue, removal feasibility caveat, plan, owner, and receipt.
- `storefront.workplace_poster_compliance_packet` (48/50): Validate workplace poster requirements with employer location, workforce type, language/accessibility, poster set, update date, display method, and review receipt.
- `storefront.occupancy_capacity_egress_packet` (49/50): Review occupancy capacity and egress with business use, square footage caveat, exits, accessible route, assembly/event status, posted limit, and approval.
- `storefront.insurance_certificate_requirements_packet` (47/50): Track insurance requirements with lease/permit/event context, coverage type, limits, additional insured, certificate expiration, renewal owner, and receipt.
- `storefront.emergency_preparedness_continuity_packet` (48/50): Prepare business continuity evidence with hazards, contacts, communications, critical operations, backup/vendor plan, drill/update cadence, and approval.
- `licensing.alcohol_tobacco_permit_packet` (49/50): Screen alcohol/tobacco operations with activity type, product, premises, ownership, federal/state/local permit caveat, age restriction, and reviewer decision.
- `licensing.professional_license_roster_packet` (48/50): Maintain professional license rosters with role, license number/source, jurisdiction, expiration, continuing-education caveat, renewal owner, and status.
- `economicdevelopment.sbdc_counseling_intake_packet` (47/50): Prepare local assistance intake with business stage, location, counseling need, confidentiality caveat, documents needed, advisor handoff, and follow-up receipt.
- `economicdevelopment.grant_incentive_eligibility_packet` (48/50): Screen grants and incentives with program, applicant type, location, eligibility, match/cost-share caveat, deadline, documents, and reviewer decision.
- `economicdevelopment.market_area_demographics_packet` (47/50): Create market-area evidence with business address, trade area, NAICS/category, population/income/business indicators, geography caveat, source date, and summary.
- `economicdevelopment.federal_contracting_registration_packet` (49/50): Coordinate federal contracting readiness with legal entity, UEI/SAM status, reps/certs caveat, NAICS, ownership programs, expiration, and renewal receipt.

## Highest-Fit Candidates

- `inspections.fire_life_safety_preinspection_packet` - Fire Life Safety Preinspection Packet
- `inspections.health_department_food_permit_packet` - Health Department Food Permit Packet
- `smallbusiness.license_permit_inventory_packet` - License Permit Inventory Packet
- `economicdevelopment.federal_contracting_registration_packet` - Federal Contracting Registration Packet
- `inspections.corrective_action_reinspection_packet` - Corrective Action Reinspection Packet
- `licensing.alcohol_tobacco_permit_packet` - Alcohol Tobacco Permit Packet
- `permits.building_tenant_improvement_packet` - Building Tenant Improvement Permit Packet
- `permits.zoning_use_occupancy_packet` - Zoning Use Occupancy Packet
- `smallbusiness.boi_reporting_status_packet` - BOI Reporting Status Packet
- `smallbusiness.ein_tax_id_registration_packet` - EIN Tax ID Registration Packet
- `smallbusiness.entity_registration_dba_packet` - Small Business Entity Registration DBA Packet
- `storefront.ada_barrier_removal_packet` - Storefront ADA Barrier Removal Packet

## Teleon Takeaways

- Formation and tax workflows need entity, jurisdiction, owner/responsible
  party, BOI, EIN, tax type, filing cadence, sensitive-data scope, and approval
  receipts.
- Permit and storefront workflows need location, activity/use, jurisdiction,
  permit type, application state, accessibility, occupancy, insurance, and local
  authority caveat receipts.
- Inspection workflows need site, occupancy/use, code/source, violation,
  corrective action, owner, evidence, reinspection, and closure receipts.
- Economic-development workflows need business stage/location, program/source,
  eligibility, geography, deadline, UEI/SAM status, sensitive-data scope, and
  review receipts.

## Honest Gaps

- No package was installed and no SBA, IRS, FinCEN, USPTO, DOL, OSHA, ADA,
  Access Board, ICC, NFPA, FDA, TTB, Ready.gov, Census, EDA, Grants.gov,
  SAM.gov, cloud resource, paid API, secret, browser, container, tax system,
  business registry, permitting portal, inspection system, grant system, or
  production storefront system was executed or called by this batch.
- Public official docs and standards were used as source context for candidate
  capability design, not as proof that any small-business registration, license,
  permit, inspection, tax, storefront, grant, SAM, or economic-development
  integration is configured or healthy.
