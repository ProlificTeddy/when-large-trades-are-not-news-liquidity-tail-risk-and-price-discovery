import numpy as np
import torch
import torch.nn.functional as F

class LiquidityTailRiskModel:
    def __init__(self, tail_index=3.0, informed_strength=0.5):
        """
        Initialize the model with tail index and informed trader strength.
        :param tail_index: Tail index for the Student-t distribution (controls heavy-tailedness).
        :param informed_strength: Strength of informed traders (controls private information impact).
        """
        self.tail_index = tail_index
        self.informed_strength = informed_strength

    def student_t_noise(self, size):
        """
        Generate noise from a Student-t distribution with the specified tail index.
        :param size: Number of samples to generate.
        :return: Noise samples.
        """
        return np.random.standard_t(self.tail_index, size=size)

    def price_impact(self, order_flow):
        """
        Compute price impact based on order flow and tail index.
        :param order_flow: Aggregate order flow (informed + uninformed).
        :return: Price impact.
        """
        # Separate informed and uninformed components
        informed_flow = self.informed_strength * order_flow
        uninformed_flow = (1 - self.informed_strength) * order_flow

        # Heavy-tailed liquidity demand affects price impact
        liquidity_noise = self.student_t_noise(len(order_flow))
        adjusted_flow = uninformed_flow + liquidity_noise

        # Price impact is concave under heavy-tailed liquidity demand
        price_impact = torch.tanh(torch.tensor(informed_flow + adjusted_flow, dtype=torch.float32))
        return price_impact

    def equilibrium_price(self, order_flow, fundamental_value):
        """
        Compute equilibrium price based on order flow and fundamental value.
        :param order_flow: Aggregate order flow (informed + uninformed).
        :param fundamental_value: True fundamental value of the asset.
        :return: Equilibrium price.
        """
        price_impact = self.price_impact(order_flow)
        equilibrium_price = fundamental_value + price_impact.mean().item()
        return equilibrium_price

if __name__ == '__main__':
    # Dummy data for testing
    np.random.seed(42)
    torch.manual_seed(42)

    # Initialize model
    model = LiquidityTailRiskModel(tail_index=3.0, informed_strength=0.5)

    # Generate dummy order flow and fundamental value
    order_flow = np.random.normal(0, 1, size=100)  # Aggregate order flow
    fundamental_value = 100.0  # True fundamental value of the asset

    # Compute equilibrium price
    equilibrium_price = model.equilibrium_price(order_flow, fundamental_value)
    print(f"Equilibrium Price: {equilibrium_price}")