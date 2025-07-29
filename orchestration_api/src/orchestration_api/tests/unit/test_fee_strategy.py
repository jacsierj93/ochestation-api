import unittest
from orchestration_api.domain.services.FeeStrategy import FeeContext, DebitCardFeeStrategy, CreditCardFeeStrategy

class TestFeeStrategy(unittest.TestCase):

    def setUp(self):
        self.fee_strategy = FeeContext()

    def test_debit_card_fee(self):
        transaction_amount = 100.00
        expected_fee = 2.00  # 2% of 100.00
        self.fee_strategy.set_strategy(DebitCardFeeStrategy())
        fee = self.fee_strategy.calculate_fee(transaction_amount, 'debit_card')
        self.assertEqual(fee, expected_fee)

    def test_credit_card_fee(self):
        transaction_amount = 100.00
        expected_fee = 4.00  # 4% of 100.00
        self.fee_strategy.set_strategy(DebitCardFeeStrategy())
        fee = self.fee_strategy.calculate_fee(transaction_amount, 'credit_card')
        self.assertEqual(fee, expected_fee)

if __name__ == '__main__':
    unittest.main() 