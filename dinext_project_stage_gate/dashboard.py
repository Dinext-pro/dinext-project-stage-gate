"""Optional navigation cards for the widget catalog."""

from frappe import _


def provide():
	return {
		"presets": {
			"dinext_project_stage_gate.project_governance_model": {
				"title": _("Project Governance Model"),
				"app": "dinext_project_stage_gate",
				"definition": {
					"kind": "navigation",
					"target_type": "DocType",
					"target": "Project Governance Model",
					"title": _("Project Governance Model"),
					"description": _(
						"Defines lifecycle stages, entry and exit criteria, expected duration, and checkpoint templates."
					),
					"icon": "review",
				},
			},
			"dinext_project_stage_gate.stage_gate_template": {
				"title": _("Stage Gate Template"),
				"app": "dinext_project_stage_gate",
				"definition": {
					"kind": "navigation",
					"target_type": "DocType",
					"target": "Stage Gate Template",
					"title": _("Stage Gate Template"),
					"description": _(
						"Reusable stage-gate checkpoint templates with mandatory checklist items and evidence requirements."
					),
					"icon": "milestone",
				},
			},
			"dinext_project_stage_gate.project_stage": {
				"title": _("Project Stage"),
				"app": "dinext_project_stage_gate",
				"definition": {
					"kind": "navigation",
					"target_type": "DocType",
					"target": "Project Stage",
					"title": _("Project Stage"),
					"description": _(
						"Master list of lifecycle stages with code, sequence, description, and gate requirement."
					),
					"icon": "gantt",
				},
			},
		},
	}
