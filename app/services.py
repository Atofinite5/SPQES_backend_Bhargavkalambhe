from app.schemas import EvaluationInput, EvaluationResult, ScoreBreakdown, SkillLevel

class EvaluationService:
    @staticmethod
    def calculate_experience_score(years: float) -> float:
        if years < 1:
            return 5.0
        elif years < 3:
            return 10.0
        elif years < 5:
            return 15.0
        elif years < 8:
            return 20.0
        else:
            return 25.0

    @staticmethod
    def calculate_projects_score(projects: int) -> float:
        if projects <= 5:
            return 5.0
        elif projects <= 10:
            return 10.0
        elif projects <= 20:
            return 15.0
        elif projects <= 50:
            return 20.0
        else:
            return 25.0

    @staticmethod
    def calculate_skill_score(level: SkillLevel) -> float:
        mapping = {
            SkillLevel.JUNIOR: 5.0,
            SkillLevel.INTERMEDIATE: 10.0,
            SkillLevel.ADVANCED: 15.0,
            SkillLevel.EXPERT: 20.0
        }
        return mapping.get(level, 0.0)

    @staticmethod
    def calculate_rating_score(rating: float) -> float:
        # Max 20 points. Rating is 0-5.
        # Score = (Rating / 5) * 20 -> Rating * 4
        return round(rating * 4.0, 2)

    @staticmethod
    def calculate_profile_score(completeness: float) -> float:
        # Max 10 points. Completeness is 0-100.
        # Score = (Completeness / 100) * 10 -> Completeness / 10
        return round(completeness / 10.0, 2)

    @staticmethod
    def determine_category(score: float) -> str:
        if score < 40:
            return "Low"
        elif score < 70:
            return "Medium"
        else:
            return "High"

    def evaluate_provider(self, data: EvaluationInput) -> EvaluationResult:
        exp_score = self.calculate_experience_score(data.years_of_experience)
        proj_score = self.calculate_projects_score(data.completed_projects)
        skill_score = self.calculate_skill_score(data.primary_skill_level)
        rating_score = self.calculate_rating_score(data.client_rating)
        prof_score = self.calculate_profile_score(data.profile_completeness)

        total_score = exp_score + proj_score + skill_score + rating_score + prof_score
        # Cap at 100 just in case of rounding weirdness, though logic seems safe.
        total_score = min(total_score, 100.0)

        category = self.determine_category(total_score)

        breakdown = ScoreBreakdown(
            experience_score=exp_score,
            projects_score=proj_score,
            skill_score=skill_score,
            rating_score=rating_score,
            profile_score=prof_score
        )

        return EvaluationResult(
            provider_id=data.provider_id,
            quality_score=total_score,
            quality_category=category,
            breakdown=breakdown
        )
