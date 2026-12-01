"""Curated Machinery Directive, DIN EN ISO, and ATEX compliance clause knowledge base."""

from dataclasses import dataclass


@dataclass(frozen=True)
class StandardClause:
    """Single engineering standard requirement used for specification auditing."""

    clause_id: str
    standard: str
    category: str
    severity: str
    title: str
    requirement_text: str
    verification_keywords: tuple[str, ...]
    clarification_question: str


STANDARDS_KB: tuple[StandardClause, ...] = (
    StandardClause(
        clause_id="MD-01",
        standard="2006/42/EC Annex I",
        category="Machinery Safety",
        severity="Critical",
        title="CE Conformity & Technical File",
        requirement_text="Machinery delivery requires EU Declaration of Conformity, CE marking, and complete technical construction file.",
        verification_keywords=("ce", "2006/42", "conformity", "declaration of conformity", "konformität"),
        clarification_question="Confirm inclusion of EU Declaration of Conformity (2006/42/EC) and CE technical file in delivery scope.",
    ),
    StandardClause(
        clause_id="ISO12100-01",
        standard="EN ISO 12100",
        category="Risk Assessment",
        severity="Critical",
        title="Hazard Identification & Risk Assessment",
        requirement_text="Documented mechanical, electrical, thermal, and crushing hazard risk assessment with protective guarding measures.",
        verification_keywords=("12100", "risk assessment", "risikobeurteilung", "hazard", "guarding"),
        clarification_question="Provide formal EN ISO 12100 Risk Assessment covering mechanical pinch/crush hazards and fixed/interlocked guards.",
    ),
    StandardClause(
        clause_id="ISO13849-01",
        standard="EN ISO 13849-1",
        category="Functional Safety",
        severity="Critical",
        title="Safety Control Circuit & Performance Level (PLr)",
        requirement_text="Emergency stop, safety door interlocks, and safe torque off (STO) circuits must specify required Performance Level PLr (e.g. PLd/PLe).",
        verification_keywords=("13849", "plr", "pld", "ple", "emergency stop", "not-halt", "sto", "safety relay"),
        clarification_question="Specify required Performance Level (PLr per EN ISO 13849-1) and SISTEMA verification for E-Stop and interlock circuits.",
    ),
    StandardClause(
        clause_id="ISO10628-01",
        standard="DIN EN ISO 10628 / DIN 28000",
        category="Process & P&ID",
        severity="High",
        title="Process & Instrumentation Diagram (P&ID)",
        requirement_text="Piping, valves, pneumatic conveying lines, pressure transmitters, and vessel tags must follow standardized P&ID flowsheet symbology.",
        verification_keywords=("10628", "28000", "p&id", "r&i", "piping", "instrumentation", "valve tag"),
        clarification_question="Deliver updated P&ID / R&I flowsheets compliant with DIN EN ISO 10628 including full instrument and valve tagging.",
    ),
    StandardClause(
        clause_id="ATEX-01",
        standard="ATEX 2014/34/EU",
        category="Explosion Protection",
        severity="High",
        title="Dust / Gas Explosion Zoning & Equipotential Bonding",
        requirement_text="Bulk powder handling, silos, and filters must define ATEX Zone 20/21/22 ratings, antistatic grounding, and explosion venting.",
        verification_keywords=("atex", "2014/34", "zone 20", "zone 21", "zone 22", "grounding", "explosion", "dust"),
        clarification_question="Clarify ATEX zoning (2014/34/EU) for bulk dust handling, equipotential bonding, and explosion relief panels.",
    ),
    StandardClause(
        clause_id="TOL-01",
        standard="DIN ISO 2768 / GD&T",
        category="Mechanical Design",
        severity="Medium",
        title="General Tolerances & Structural Load Spec",
        requirement_text="Machined components, aluminum extrusions, and welded frames require explicit tolerance classes, wind/seismic load cases, and material certs.",
        verification_keywords=("2768", "tolerance", "toleranz", "gd&t", "3.1", "en 10204", "wind load", "corrosion"),
        clarification_question="Specify general machining/welding tolerances (DIN ISO 2768), EN 10204 3.1 material certificates, and corrosion protection class.",
    ),
    StandardClause(
        clause_id="ACC-01",
        standard="FAT / SAT Protocol",
        category="Acceptance & QA",
        severity="High",
        title="Factory & Site Acceptance Testing",
        requirement_text="Binding FAT (Factory Acceptance Test) and SAT (Site Acceptance Test) test protocols with vibration, noise, and cycle-time KPIs.",
        verification_keywords=("fat", "sat", "acceptance test", "endabnahme", "commissioning", "inbetriebnahme"),
        clarification_question="Define measurable FAT and SAT acceptance criteria (cycle time, vibration limits, leakage rate, commissioning sign-off).",
    ),
    StandardClause(
        clause_id="DOC-01",
        standard="EN IEC 82079-1",
        category="Documentation",
        severity="Medium",
        title="Multilingual O&M Manuals & Spare Parts",
        requirement_text="Operation and maintenance manuals, spare-parts lists, and preventive maintenance intervals in target plant language.",
        verification_keywords=("manual", "betriebsanleitung", "82079", "spare parts", "maintenance", "ersatzteil"),
        clarification_question="Confirm delivery of O&M documentation (EN IEC 82079-1), recommended 2-year spare parts list, and PM schedule.",
    ),
)

SAMPLE_SPECS: dict[str, str] = {
    "Pneumatic Bulk Conveying System (Incomplete Draft)": (
        "Scope: Supply of pneumatic bulk solids conveying system for 12 t/h polymer powder.\n"
        "Includes rotary airlock feeder, 45 kW VFD blower, stainless steel piping, and bag filter.\n"
        "Delivery requires manual documentation and commissioning support at client site."
    ),
    "Pneumatic Conveying Line (Well-Specified Turnkey)": (
        "Scope: Turnkey pneumatic bulk conveying plant per Machinery Directive 2006/42/EC with CE Declaration of Conformity.\n"
        "Safety: Formal EN ISO 12100 risk assessment and EN ISO 13849-1 emergency stop / STO circuit rated PLd.\n"
        "Process: Full P&ID diagrams per DIN EN ISO 10628 and DIN 28000 with valve tagging.\n"
        "Explosion Protection: ATEX 2014/34/EU Zone 21 inside filter/silo with grounding.\n"
        "QA & Docs: EN 10204 3.1 certs, DIN ISO 2768 tolerances, FAT & SAT acceptance test protocol, EN IEC 82079-1 O&M manual and spare parts list."
    ),
    "Automated Coastal Shading & Drive Assembly (Partial)": (
        "Scope: Heavy-duty motorized aluminum extrusion louver facade for coastal installation.\n"
        "Design: Custom die-cast brackets with DIN ISO 2768 tolerances, marine-grade corrosion coating, and wind load calculation.\n"
        "Controls: 24V DC drive motors with limit switches and emergency stop pushbuttons.\n"
        "QA: FAT prototype test at factory and SAT commissioning on site."
    ),
    "PVD Vacuum Coating Plant (Draft RFQ)": (
        "Scope: High-vacuum PVD surface coating chamber with planetary substrate fixture and turbo pumps.\n"
        "Requires EU conformity CE declaration, interlocking chamber door safety circuit, and piping/vacuum P&ID.\n"
        "Spare parts list and maintenance manual required in German and English."
    ),
}
