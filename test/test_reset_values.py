from peakrdl_pyral_runtime import model as pyral
from pyral_testutils.pyral_testcase import PyRALTestcase


class TestResetValues(PyRALTestcase):
    def test_field_with_reset_values(self) -> None:
        """Test fields that have reset values declared in the RDL."""
        self.export([
            "rdl_src/structural.rdl"
        ])
        import structural
        ral: pyral.RALGroup = structural.get_ral()

        self.assertEqual(ral.r0.a.reset_value, 0x23)
        self.assertEqual(ral.r0.b.reset_value, 0)
        self.assertIsNotNone(ral.r0.b.reset_value)
        self.assertEqual(ral.r0.c.reset_value, 1)
        self.assertEqual(ral.sub1.r1.x.reset_value, 1)
        self.assertEqual(ral.r1[1][2][3].a.reset_value, 0x23)


    def test_fields_with_no_reset_value(self) -> None:
        """Test fields that have no reset value declared."""
        self.export([
            "rdl_src/structural.rdl"
        ])
        import structural
        ral: pyral.RALGroup = structural.get_ral()

        self.assertIsNone(ral.r2.a.reset_value)
        self.assertIsNone(ral.r2.b.reset_value)
        self.assertIsNone(ral.r2.c.reset_value)
        self.assertIsNone(ral.r2.d.reset_value)
