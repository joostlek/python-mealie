"""Models for Mealie."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime, time
from enum import StrEnum
from typing import Any

from mashumaro import DataClassDictMixin, field_options
from mashumaro.config import BaseConfig
from mashumaro.mixins.orjson import DataClassORJSONMixin
from mashumaro.types import SerializationStrategy


class OptionalStringSerializationStrategy(SerializationStrategy):
    """Serialization strategy for optional strings."""

    def serialize(self, value: str | None) -> str | None:
        """Serialize optional string."""
        return value

    def deserialize(self, value: str | None) -> str | None:
        """Deserialize optional string."""
        if not value:
            return None
        val = value.strip()
        return val if val else None


class OrderDirection(StrEnum):
    """OrderDirection type."""

    ASCENDING = "asc"
    DESCENDING = "desc"


class ShoppingItemsOrderBy(StrEnum):
    """ShoppingItemOrderBy type."""

    POSITION = "position"


class RegisteredParser(StrEnum):
    """RegisteredParser type."""

    NLP = "nlp"
    BRUTE = "brute"
    OPENAI = "openai"


class WebhookType(StrEnum):
    """WebhookType type."""

    MEALPLAN = "mealplan"


@dataclass
class About(DataClassORJSONMixin):
    """About model."""

    version: str


@dataclass
class StartupInfo(DataClassORJSONMixin):
    """StartupInfo model."""

    is_first_login: bool = field(metadata=field_options(alias="isFirstLogin"))


@dataclass
class GroupPreferences(DataClassORJSONMixin):
    """GroupPreferences model."""

    group_id: str = field(metadata=field_options(alias="groupId"))
    preferences_id: str = field(metadata=field_options(alias="id"))
    private_group: bool = field(
        default=True, metadata=field_options(alias="privateGroup")
    )
    show_announcements: bool = field(
        default=True, metadata=field_options(alias="showAnnouncements")
    )


@dataclass
class AIProviderSummary(DataClassORJSONMixin):
    """AIProviderSummary model."""

    provider_id: str = field(metadata=field_options(alias="id"))
    name: str


@dataclass
class AIProviderSettings(DataClassORJSONMixin):
    """AIProviderSettings model."""

    default_provider_id: str | None = field(
        metadata=field_options(alias="defaultProviderId")
    )
    audio_provider_id: str | None = field(
        metadata=field_options(alias="audioProviderId")
    )
    image_provider_id: str | None = field(
        metadata=field_options(alias="imageProviderId")
    )
    providers: list[AIProviderSummary]
    ai_enabled: bool = field(metadata=field_options(alias="aiEnabled"))
    audio_provider_enabled: bool = field(
        metadata=field_options(alias="audioProviderEnabled")
    )
    image_provider_enabled: bool = field(
        metadata=field_options(alias="imageProviderEnabled")
    )


@dataclass
class GroupSummary(DataClassORJSONMixin):
    """GroupSummary model."""

    name: str
    group_id: str = field(metadata=field_options(alias="id"))
    slug: str
    preferences: GroupPreferences | None = None
    ai_provider_settings: AIProviderSettings | None = field(
        default=None, metadata=field_options(alias="aiProviderSettings")
    )


@dataclass
class HouseholdPreferences(DataClassORJSONMixin):
    """HouseholdPreferences model."""

    preferences_id: str = field(metadata=field_options(alias="id"))
    private_household: bool = field(
        default=True, metadata=field_options(alias="privateHousehold")
    )
    show_announcements: bool = field(
        default=True, metadata=field_options(alias="showAnnouncements")
    )
    lock_recipe_edits_from_other_households: bool = field(
        default=True, metadata=field_options(alias="lockRecipeEditsFromOtherHouseholds")
    )
    first_day_of_week: int = field(
        default=0, metadata=field_options(alias="firstDayOfWeek")
    )
    recipe_public: bool = field(
        default=True, metadata=field_options(alias="recipePublic")
    )
    recipe_show_nutrition: bool = field(
        default=False, metadata=field_options(alias="recipeShowNutrition")
    )
    recipe_show_assets: bool = field(
        default=False, metadata=field_options(alias="recipeShowAssets")
    )
    recipe_landscape_view: bool = field(
        default=False, metadata=field_options(alias="recipeLandscapeView")
    )
    recipe_disable_comments: bool = field(
        default=False, metadata=field_options(alias="recipeDisableComments")
    )


@dataclass
class HouseholdUserSummary(DataClassORJSONMixin):
    """HouseholdUserSummary model."""

    user_id: str = field(metadata=field_options(alias="id"))
    full_name: str = field(metadata=field_options(alias="fullName"))


@dataclass
class Webhook(DataClassORJSONMixin):
    """Webhook model."""

    scheduled_time: time = field(metadata=field_options(alias="scheduledTime"))
    group_id: str = field(metadata=field_options(alias="groupId"))
    household_id: str = field(metadata=field_options(alias="householdId"))
    webhook_id: str = field(metadata=field_options(alias="id"))
    enabled: bool = True
    name: str = ""
    url: str = ""
    webhook_type: WebhookType = field(
        default=WebhookType.MEALPLAN, metadata=field_options(alias="webhookType")
    )


@dataclass
class HouseholdSummary(DataClassORJSONMixin):
    """HouseholdSummary model."""

    group_id: str = field(metadata=field_options(alias="groupId"))
    name: str
    household_id: str = field(metadata=field_options(alias="id"))
    slug: str
    group: str
    preferences: HouseholdPreferences | None = None
    users: list[HouseholdUserSummary] | None = None
    webhooks: list[Webhook] = field(default_factory=list)


@dataclass
class UserInfo(DataClassORJSONMixin):
    """UserInfo model."""

    user_id: str = field(metadata=field_options(alias="id"))
    username: str
    email: str
    full_name: str = field(metadata=field_options(alias="fullName"))


@dataclass
class Theme(DataClassORJSONMixin):
    """Theme model."""

    light_primary: str = field(metadata=field_options(alias="lightPrimary"))
    light_accent: str = field(metadata=field_options(alias="lightAccent"))
    light_secondary: str = field(metadata=field_options(alias="lightSecondary"))
    light_success: str = field(metadata=field_options(alias="lightSuccess"))
    light_info: str = field(metadata=field_options(alias="lightInfo"))
    light_warning: str = field(metadata=field_options(alias="lightWarning"))
    light_error: str = field(metadata=field_options(alias="lightError"))
    dark_primary: str = field(metadata=field_options(alias="darkPrimary"))
    dark_accent: str = field(metadata=field_options(alias="darkAccent"))
    dark_secondary: str = field(metadata=field_options(alias="darkSecondary"))
    dark_success: str = field(metadata=field_options(alias="darkSuccess"))
    dark_info: str = field(metadata=field_options(alias="darkInfo"))
    dark_warning: str = field(metadata=field_options(alias="darkWarning"))
    dark_error: str = field(metadata=field_options(alias="darkError"))


@dataclass
class Tag(DataClassORJSONMixin):
    """Tag model."""

    tag_id: str = field(metadata=field_options(alias="id"))
    name: str
    slug: str


@dataclass
class Category(DataClassORJSONMixin):
    """Category model."""

    category_id: str = field(metadata=field_options(alias="id"))
    name: str
    slug: str


@dataclass
class Tool(DataClassORJSONMixin):
    """Tool model."""

    tool_id: str = field(metadata=field_options(alias="id"))
    name: str
    slug: str


@dataclass
class Ingredient(DataClassORJSONMixin):
    """Ingredient model."""

    quantity: float | None
    note: str
    title: str | None
    display: str | None
    unit: Unit | None
    food: Food | None
    reference_id: str = field(metadata=field_options(alias="referenceId"))
    original_text: str | None = field(
        default=None, metadata=field_options(alias="originalText")
    )
    referenced_recipe: Recipe | None = field(
        default=None, metadata=field_options(alias="referencedRecipe")
    )
    is_food: bool | None = field(default=None, metadata=field_options(alias="isFood"))


@dataclass
class Food(DataClassORJSONMixin):
    """Food model."""

    food_id: str | None = field(metadata=field_options(alias="id"))
    name: str
    description: str
    aliases: list[str]
    created_at: datetime | None = field(
        default=None, metadata=field_options(alias="createdAt")
    )
    updated_at: datetime | None = field(
        default=None, metadata=field_options(alias="updatedAt")
    )
    plural_name: str | None = field(
        default=None, metadata=field_options(alias="pluralName")
    )
    label_id: str | None = field(default=None, metadata=field_options(alias="labelId"))
    label: Label | None = None
    households_with_ingredient_food: list[str] | None = field(
        default=None, metadata=field_options(alias="householdsWithIngredientFood")
    )
    extras: dict[str, str] | None = None

    @classmethod
    def __pre_deserialize__(cls, d: dict[Any, Any]) -> dict[Any, Any]:
        """Normalize field names before deserialization to handle API inconsistencies."""
        # Handle both 'updateAt' and 'updatedAt', v3 uses 'updatedAt' while earlier use 'updateAt'
        if "updateAt" in d and "updatedAt" not in d:
            d["updatedAt"] = d.pop("updateAt")
        return d


@dataclass
class Instruction(DataClassORJSONMixin):
    """Instruction model."""

    @classmethod
    def __pre_deserialize__(cls, d: dict[Any, Any]) -> dict[Any, Any]:
        """Normalize reference objects returned by Mealie."""
        d["ingredientReferences"] = [
            reference if isinstance(reference, str) else reference.get("referenceId")
            for reference in d.get("ingredientReferences") or []
        ]
        return d

    instruction_id: str = field(metadata=field_options(alias="id"))
    text: str
    ingredient_references: list[str] = field(
        metadata=field_options(alias="ingredientReferences")
    )
    title: str | None = field(
        default=None,
        metadata=field_options(
            serialization_strategy=OptionalStringSerializationStrategy()
        ),
    )
    recipe_notes: list[RecipeNote] = field(
        default_factory=list, metadata=field_options(alias="recipeNotes")
    )
    duration_seconds: int | None = field(
        default=None, metadata=field_options(alias="durationSeconds")
    )


@dataclass
class Label(DataClassORJSONMixin):
    """Label model."""

    label_id: str = field(metadata=field_options(alias="id"))
    name: str


@dataclass
class Unit(DataClassORJSONMixin):
    """Unit model."""

    name: str
    unit_id: str | None = field(default=None, metadata=field_options(alias="id"))
    description: str = ""
    aliases: list[str] = field(default_factory=list)
    created_at: datetime | None = field(
        default=None, metadata=field_options(alias="createdAt")
    )
    updated_at: datetime | None = field(
        default=None, metadata=field_options(alias="updatedAt")
    )
    fraction: bool = False
    plural_name: str | None = field(
        default=None, metadata=field_options(alias="pluralName")
    )
    abbreviation: str | None = None
    plural_abbreviation: str | None = field(
        default=None, metadata=field_options(alias="pluralAbbreviation")
    )
    use_abbreviation: bool = field(
        default=False, metadata=field_options(alias="useAbbreviation")
    )
    extras: dict[str, str] | None = None
    standard_quantity: float | None = field(
        default=None, metadata=field_options(alias="standardQuantity")
    )
    standard_unit: str | None = field(
        default=None, metadata=field_options(alias="standardUnit")
    )

    @classmethod
    def __pre_deserialize__(cls, d: dict[Any, Any]) -> dict[Any, Any]:
        """Normalize field names before deserialization to handle API inconsistencies."""
        # Handle both 'updateAt' and 'updatedAt', v3 uses 'updatedAt' while earlier use 'updateAt'
        if "updateAt" in d and "updatedAt" not in d:
            d["updatedAt"] = d.pop("updateAt")
        return d


@dataclass
class Nutrition(DataClassORJSONMixin):
    """Recipe nutrition information."""

    calories: str | None = None
    carbohydrate_content: str | None = field(
        default=None, metadata=field_options(alias="carbohydrateContent")
    )
    cholesterol_content: str | None = field(
        default=None, metadata=field_options(alias="cholesterolContent")
    )
    fat_content: str | None = field(
        default=None, metadata=field_options(alias="fatContent")
    )
    fiber_content: str | None = field(
        default=None, metadata=field_options(alias="fiberContent")
    )
    protein_content: str | None = field(
        default=None, metadata=field_options(alias="proteinContent")
    )
    saturated_fat_content: str | None = field(
        default=None, metadata=field_options(alias="saturatedFatContent")
    )
    sodium_content: str | None = field(
        default=None, metadata=field_options(alias="sodiumContent")
    )
    sugar_content: str | None = field(
        default=None, metadata=field_options(alias="sugarContent")
    )
    trans_fat_content: str | None = field(
        default=None, metadata=field_options(alias="transFatContent")
    )
    unsaturated_fat_content: str | None = field(
        default=None, metadata=field_options(alias="unsaturatedFatContent")
    )

    class Config(BaseConfig):  # pylint: disable=too-few-public-methods
        """Mashumaro Config."""

        serialize_by_alias = True
        code_generation_options = ["TO_DICT_ADD_OMIT_NONE_FLAG"]  # noqa: RUF012


@dataclass
class BaseRecipe(DataClassORJSONMixin):
    """Recipe model."""

    recipe_id: str = field(metadata=field_options(alias="id"))
    user_id: str = field(metadata=field_options(alias="userId"))
    group_id: str = field(metadata=field_options(alias="groupId"))
    name: str
    slug: str
    description: str
    categories: list[Category] = field(metadata=field_options(alias="recipeCategory"))
    tags: list[Tag]
    tools: list[Tool]
    date_added: date | None = field(
        default=None, metadata=field_options(alias="dateAdded")
    )
    last_made: datetime | None = field(
        default=None, metadata=field_options(alias="lastMade")
    )
    total_time: str | None = field(
        default=None,
        metadata=field_options(
            alias="totalTime",
            serialization_strategy=OptionalStringSerializationStrategy(),
        ),
    )
    prep_time: str | None = field(
        default=None,
        metadata=field_options(
            alias="prepTime",
            serialization_strategy=OptionalStringSerializationStrategy(),
        ),
    )
    perform_time: str | None = field(
        default=None,
        metadata=field_options(
            alias="performTime",
            serialization_strategy=OptionalStringSerializationStrategy(),
        ),
    )
    total_time_seconds: int | None = field(
        default=None, metadata=field_options(alias="totalTimeSeconds")
    )
    prep_time_seconds: int | None = field(
        default=None, metadata=field_options(alias="prepTimeSeconds")
    )
    perform_time_seconds: int | None = field(
        default=None, metadata=field_options(alias="performTimeSeconds")
    )
    image: str | None = None
    rating: float | None = field(default=None)
    recipe_servings: float | None = field(
        default=None, metadata=field_options(alias="recipeServings")
    )
    recipe_yield_quantity: float | None = field(
        default=None, metadata=field_options(alias="recipeYieldQuantity")
    )
    recipe_yield: str | None = field(
        default=None, metadata=field_options(alias="recipeYield")
    )
    original_url: str | None = field(
        default=None, metadata=field_options(alias="orgURL")
    )
    household_id: str | None = field(
        default=None,
        metadata=field_options(
            alias="householdId",
            serialization_strategy=OptionalStringSerializationStrategy(),
        ),
    )


@dataclass
class RecipeNote(DataClassORJSONMixin):
    """Recipe note model."""

    title: str
    text: str
    reference_id: str | None = field(
        default=None, metadata=field_options(alias="referenceId")
    )

    class Config(BaseConfig):  # pylint: disable=too-few-public-methods
        """Mashumaro Config."""

        serialize_by_alias = True
        code_generation_options = ["TO_DICT_ADD_OMIT_NONE_FLAG"]  # noqa: RUF012


@dataclass(kw_only=True)
class Recipe(BaseRecipe):
    """Recipe model."""

    @classmethod
    def __pre_deserialize__(cls, d: dict[Any, Any]) -> dict[Any, Any]:
        """Resolve instruction note references returned by Mealie."""
        notes = d.get("notes") or []
        notes_by_reference = {
            note.get("referenceId"): note for note in notes if note.get("referenceId")
        }
        for instruction in d.get("recipeInstructions") or []:
            if instruction.get("recipeNotes") is not None:
                continue
            instruction_notes = []
            for reference in instruction.get("noteReferences") or []:
                reference_id = (
                    reference
                    if isinstance(reference, str)
                    else reference.get("referenceId")
                )
                if reference_id in notes_by_reference:
                    instruction_notes.append(notes_by_reference[reference_id])
            instruction["recipeNotes"] = instruction_notes
        return d

    ingredients: list[Ingredient] = field(
        metadata=field_options(alias="recipeIngredient")
    )
    instructions: list[Instruction] = field(
        metadata=field_options(alias="recipeInstructions")
    )
    nutrition: Nutrition | None = None
    notes: list[RecipeNote] | None = None
    extras: dict[str, str] = field(default_factory=dict)


@dataclass
class RecipesResponse(DataClassORJSONMixin):
    """RecipesResponse model."""

    page: int
    per_page: int
    total: int
    total_pages: int
    items: list[BaseRecipe]


@dataclass
class CategoriesResponse(DataClassORJSONMixin):
    """CategoriesResponse model."""

    items: list[Category]


@dataclass
class TagsResponse(DataClassORJSONMixin):
    """TagsResponse model."""

    items: list[Tag]


@dataclass
class ToolsResponse(DataClassORJSONMixin):
    """ToolsResponse model."""

    items: list[Tool]


class MealplanEntryType(StrEnum):
    """MealplanEntryType model."""

    DINNER = "dinner"
    LUNCH = "lunch"
    BREAKFAST = "breakfast"
    SIDE = "side"
    SNACK = "snack"
    DRINK = "drink"
    DESSERT = "dessert"


@dataclass
class Mealplan(DataClassORJSONMixin):
    """Mealplan model."""

    mealplan_id: int = field(metadata=field_options(alias="id"))
    user_id: str = field(metadata=field_options(alias="userId"))
    group_id: str = field(metadata=field_options(alias="groupId"))
    entry_type: MealplanEntryType = field(metadata=field_options(alias="entryType"))
    mealplan_date: date = field(metadata=field_options(alias="date"))
    title: str | None = field(
        metadata=field_options(
            serialization_strategy=OptionalStringSerializationStrategy()
        )
    )
    description: str | None = field(
        metadata=field_options(
            alias="text", serialization_strategy=OptionalStringSerializationStrategy()
        )
    )
    recipe: BaseRecipe | None
    household_id: str | None = field(
        default=None,
        metadata=field_options(
            alias="householdId",
            serialization_strategy=OptionalStringSerializationStrategy(),
        ),
    )


@dataclass
class MealplanResponse(DataClassORJSONMixin):
    """MealplanResponse model."""

    items: list[Mealplan]


@dataclass
class ShoppingList(DataClassORJSONMixin):
    """ShoppingList model."""

    list_id: str = field(metadata=field_options(alias="id"))
    name: str
    group_id: str | None = field(default=None, metadata=field_options(alias="groupId"))


@dataclass
class ShoppingListsResponse(DataClassORJSONMixin):
    """ShoppingListsResponse model."""

    items: list[ShoppingList]


@dataclass
class ShoppingItem(DataClassORJSONMixin):
    """ShoppingItem model."""

    item_id: str = field(metadata=field_options(alias="id"))
    list_id: str = field(metadata=field_options(alias="shoppingListId"))
    note: str
    display: str
    checked: bool
    position: int
    quantity: float
    label_id: str | None = field(default=None, metadata=field_options(alias="labelId"))
    label: Label | None = None
    food_id: str | None = field(default=None, metadata=field_options(alias="foodId"))
    food: Food | None = None
    unit_id: str | None = field(default=None, metadata=field_options(alias="unitId"))
    unit: Unit | None = None
    is_food: bool | None = field(default=None, metadata=field_options(alias="isFood"))
    disable_amount: bool | None = field(
        default=None, metadata=field_options(alias="disableAmount")
    )


@dataclass
class MutateShoppingItem(DataClassDictMixin):
    """MutateShoppingItem model."""

    item_id: str | None = field(default=None, metadata=field_options(alias="id"))
    list_id: str | None = field(
        default=None, metadata=field_options(alias="shoppingListId")
    )
    note: str | None = None
    display: str | None = None
    checked: bool | None = None
    position: int | None = None
    is_food: bool | None = field(default=None, metadata=field_options(alias="isFood"))
    disable_amount: bool | None = field(
        default=None, metadata=field_options(alias="disableAmount")
    )
    quantity: float | None = None
    label_id: str | None = field(default=None, metadata=field_options(alias="labelId"))
    food_id: str | None = field(default=None, metadata=field_options(alias="foodId"))
    unit_id: str | None = field(default=None, metadata=field_options(alias="unitId"))

    class Config(BaseConfig):  # pylint: disable=too-few-public-methods
        """Mashumaro Config."""

        serialize_by_alias = True
        # RUF012: mashumaro's BaseConfig declares this as an instance variable,
        # so a ClassVar annotation would break mypy; the list is a constant here.
        code_generation_options = ["TO_DICT_ADD_OMIT_NONE_FLAG"]  # noqa: RUF012


@dataclass
class MutateRecipe(DataClassDictMixin):
    """MutateRecipe model."""

    name: str | None = None
    description: str | None = None
    recipe_category: list[Category] | None = field(
        default=None, metadata=field_options(alias="recipeCategory")
    )
    tags: list[Tag] | None = None
    total_time: str | None = field(
        default=None, metadata=field_options(alias="totalTime")
    )
    prep_time: str | None = field(
        default=None, metadata=field_options(alias="prepTime")
    )
    perform_time: str | None = field(
        default=None, metadata=field_options(alias="performTime")
    )
    total_time_seconds: int | None = field(
        default=None, metadata=field_options(alias="totalTimeSeconds")
    )
    prep_time_seconds: int | None = field(
        default=None, metadata=field_options(alias="prepTimeSeconds")
    )
    perform_time_seconds: int | None = field(
        default=None, metadata=field_options(alias="performTimeSeconds")
    )
    image: str | None = None
    rating: float | None = None
    recipe_servings: float | None = field(
        default=None, metadata=field_options(alias="recipeServings")
    )
    recipe_yield_quantity: float | None = field(
        default=None, metadata=field_options(alias="recipeYieldQuantity")
    )
    recipe_yield: str | None = field(
        default=None, metadata=field_options(alias="recipeYield")
    )
    original_url: str | None = field(
        default=None, metadata=field_options(alias="orgURL")
    )
    ingredients: list[Ingredient] | None = field(
        default=None, metadata=field_options(alias="recipeIngredient")
    )
    instructions: list[Instruction] | None = field(
        default=None, metadata=field_options(alias="recipeInstructions")
    )
    nutrition: Nutrition | None = None
    notes: list[RecipeNote] | None = None

    class Config(BaseConfig):  # pylint: disable=too-few-public-methods
        """Mashumaro Config."""

        serialize_by_alias = True
        # RUF012: mashumaro's BaseConfig declares this as an instance variable,
        # so a ClassVar annotation would break mypy; the list is a constant here.
        code_generation_options = ["TO_DICT_ADD_OMIT_NONE_FLAG"]  # noqa: RUF012


@dataclass
class ShoppingItemsResponse(DataClassORJSONMixin):
    """ShoppingItemsResponse model."""

    items: list[ShoppingItem]


@dataclass
class Statistics(DataClassORJSONMixin):
    """Statistics model."""

    total_recipes: int = field(metadata=field_options(alias="totalRecipes"))
    total_users: int = field(metadata=field_options(alias="totalUsers"))
    total_categories: int = field(metadata=field_options(alias="totalCategories"))
    total_tags: int = field(metadata=field_options(alias="totalTags"))
    total_tools: int = field(metadata=field_options(alias="totalTools"))


@dataclass
class FoodsResponse(DataClassORJSONMixin):
    """FoodsResponse model."""

    items: list[Food]


@dataclass
class UnitsResponse(DataClassORJSONMixin):
    """UnitsResponse model."""

    items: list[Unit]


@dataclass
class RecipeRating(DataClassORJSONMixin):
    """RecipeRating model."""

    recipe_id: str = field(metadata=field_options(alias="recipeId"))
    is_favorite: bool = field(metadata=field_options(alias="isFavorite"))
    rating: float | None = None


@dataclass
class RecipeFavoritesResponse(DataClassORJSONMixin):
    """RecipeFavoritesResponse model."""

    ratings: list[RecipeRating]


@dataclass
class IngredientConfidence(DataClassORJSONMixin):
    """IngredientConfidence model."""

    average: float | None = None
    comment: float | None = None
    name: float | None = None
    unit: float | None = None
    quantity: float | None = None
    food: float | None = None


@dataclass
class ParsedIngredient(DataClassORJSONMixin):
    """ParsedIngredient model."""

    ingredient: Ingredient
    input: str | None = None
    confidence: IngredientConfidence = field(default_factory=IngredientConfidence)
