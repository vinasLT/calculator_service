from pydantic import BaseModel, Field

from app.enums.auction import AuctionEnum
from app.enums.fee_type import FeeTypeEnum
from app.enums.vehicle_type import VehicleTypeEnum
from app.schemas.location import GetLocationsIn, LocationPage


class CalculatorDataIn(BaseModel):
    price: int = Field(..., gt=0, description="Price for vehicle")
    auction: AuctionEnum = Field(..., description="Auction")
    fee_type: FeeTypeEnum | None = Field(description="Fee type", default=FeeTypeEnum.NON_CLEAN_TITLE_FEE)
    vehicle_type: VehicleTypeEnum = Field(...,description="Vehicle type")
    destination: str | None = Field(None, description="Destination (Port in Europe)")
    location: str = Field(..., description="Location")
    is_us_vehicle: bool = Field(default=False, description="If true, VAT/tax is excluded from EU calculations")
    is_ev: bool = Field(default=False, description="If true, add the electric-vehicle surcharge")

class CalculatorWithoutDetailsIn(BaseModel):
    price: int = Field(..., gt=0, description="Price for vehicle")
    destination: str | None = Field(None, description="Destination (Port in Europe)")
    is_us_vehicle: bool = Field(default=False, description="If true, VAT/tax is excluded from EU calculations")
    is_ev: bool = Field(default=False, description="If true, add the electric-vehicle surcharge")
