"""
Livability Index Calculator
Computes safety score and occupancy status based on defects
"""

from typing import List, Dict, Any


# Category weights
DEFECT_WEIGHTS = {
    'Structural': 5.0,
    'Electrical': 10.0,
    'Moisture': 3.0,
    'Cosmetic': 0.5
}

# Building code mappings (simplified)
BUILDING_CODE_MAPPINGS = {
    'crack': 'IRC Section R322.1 - Foundation Design and Construction',
    'water_damage': 'IRC Section R322.2 - Water-resistant barriers',
    'mold': 'IRC Section R322.3 - Moisture Management',
    'electrical_hazard': 'IRC Section E3401 - General Electrical Requirements',
    'rust': 'IRC Section R505 - Connections and Fastening',
    'paint_peeling': 'IRC Section R302.13 - Protective finish'
}


class LiveabilityCalculator:
    """
    Calculates Livability Score using weighted formula:
    L = 100 - (Σ(W_c × S_d) + P_critical)
    
    Where:
    - W_c = Category weight (Structural, Electrical, Moisture, Cosmetic)
    - S_d = Severity score (1-5)
    - P_critical = Penalty for critical issues (-50)
    """
    
    def __init__(self):
        self.weights = DEFECT_WEIGHTS
        self.code_mappings = BUILDING_CODE_MAPPINGS
    
    def calculate_score(self, defects: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Calculate Livability Score from defect list.
        """
        
        if not defects:
            return {
                'livability_score': 100,
                'status': 'Green',
                'status_emoji': '🟢',
                'occupancy': 'Safe to Occupy',
                'description': 'No defects detected. Property is safe.',
                'critical_issues': []
            }
        
        # Calculate base penalty
        total_penalty = 0.0
        critical_penalty = 0.0
        critical_issues = []
        
        for defect in defects:
            category = defect.get('category', 'Unknown')
            severity = defect.get('severity_1_to_5', 3)
            defect_type = defect.get('type', 'unknown')
            
            weight = self.weights.get(category, 1.0)
            penalty = weight * severity
            total_penalty += penalty
            
            # Apply critical penalty for Electrical issues with high severity
            if category == 'Electrical' and severity >= 4:
                critical_penalty += 50
                critical_issues.append({
                    'type': defect_type,
                    'severity': severity,
                    'location': defect.get('location', 'Unknown'),
                    'code': self.code_mappings.get(defect_type, 'IRC violation')
                })
        
        # Calculate final score
        livability_score = 100 - (total_penalty + critical_penalty)
        livability_score = max(0, min(100, livability_score))  # Clamp 0-100
        
        # Determine status
        if livability_score >= 80:
            status = 'Green'
            status_emoji = '🟢'
            occupancy = 'Safe to Occupy'
            occupancy_class = 'safe'
        elif livability_score >= 50:
            status = 'Yellow'
            status_emoji = '🟡'
            occupancy = 'Conditional Occupancy (Repairs within 30 days)'
            occupancy_class = 'conditional'
        else:
            status = 'Red'
            status_emoji = '🔴'
            occupancy = 'Unsafe - Do Not Enter'
            occupancy_class = 'unsafe'
        
        return {
            'livability_score': round(livability_score, 1),
            'status': status,
            'status_emoji': status_emoji,
            'occupancy': occupancy,
            'occupancy_class': occupancy_class,
            'total_penalty': round(total_penalty, 2),
            'critical_penalty': round(critical_penalty, 2),
            'critical_issues': critical_issues,
            'description': self._get_description(livability_score, status),
            'recommendations': self._get_recommendations(critical_issues)
        }
    
    def _get_description(self, score: float, status: str) -> str:
        """Generate narrative description."""
        if status == 'Green':
            return f'Property is safe with a score of {score}%. All systems meet safety standards.'
        elif status == 'Yellow':
            return f'Property has minor defects (score: {score}%). Repairs must be completed within 30 days for continued occupancy.'
        else:
            return f'Property is unsafe with a score of {score}%. Critical defects require immediate remediation before occupancy.'
    
    def _get_recommendations(self, critical_issues: List[Dict[str, Any]]) -> List[str]:
        """Generate repair recommendations."""
        recommendations = []
        
        if not critical_issues:
            recommendations.append('Schedule preventive maintenance inspections every 6 months.')
            recommendations.append('Monitor for any signs of water intrusion or structural changes.')
        else:
            for issue in critical_issues:
                if issue['type'] == 'electrical_hazard':
                    recommendations.append('⚡ URGENT: Hire licensed electrician to assess and repair electrical hazards.')
                elif issue['type'] == 'water_damage':
                    recommendations.append('💧 URGENT: Address water intrusion source and perform mold remediation.')
                elif issue['type'] == 'crack':
                    recommendations.append('🔨 URGENT: Structural engineer assessment required before occupancy.')
        
        recommendations.append('Obtain contractor quotes from licensed professionals.')
        recommendations.append('Document all repairs with before/after photos and receipts.')
        
        return recommendations
    
    def get_risk_by_category(self, defects: List[Dict[str, Any]]) -> Dict[str, float]:
        """
        Calculate risk score by defect category.
        """
        category_risk = {}
        
        for defect in defects:
            category = defect.get('category', 'Unknown')
            severity = defect.get('severity_1_to_5', 3)
            weight = self.weights.get(category, 1.0)
            
            if category not in category_risk:
                category_risk[category] = 0
            
            category_risk[category] += weight * severity
        
        return category_risk
