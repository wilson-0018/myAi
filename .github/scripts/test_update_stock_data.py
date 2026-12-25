import unittest
from unittest.mock import patch
import update_stock_data as updater


class QuoteTests(unittest.TestCase):
    def test_pe_uses_decimal_dynamic_field_not_market_cap(self):
        rows = [{"f12":"603986", "f9":9.98, "f115":12.66, "f20":147200425386, "f21":140247202176}]
        self.assertEqual(updater.parse_pe_items(rows), {"603986":{"pe":9.98,"pe_ttm":12.66}})

    def test_missing_and_loss_values_are_not_live_pe(self):
        rows = [{"f12":"688008", "f9":"-", "f115":-3}, {"f12":"603986", "f9":float('inf'),"f115":20}, {"f12":"513310","f9":12,"f115":12}]
        self.assertEqual(updater.parse_pe_items(rows), {"688008":{"pe":None,"pe_ttm":None},"603986":{"pe":None,"pe_ttm":20}})

    def test_quote_timestamp_comes_from_feed(self):
        fields = ['兆易创新','206.49','206.50','209.09'] + ['0']*26 + ['2026-12-25','09:41:57','00']
        data, date = updater.parse_sina_data('var hq_str_sh603986="'+','.join(fields)+'";')
        self.assertEqual(data['603986']['quote_time'], '2026-12-25 09:41:57')
        self.assertEqual(date, '2026-12-25')

if __name__ == '__main__': unittest.main()
