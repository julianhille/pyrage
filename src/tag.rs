// Classic (non-PQ) types are deprecated in age 0.13 but kept for compatibility.
#![allow(deprecated)]

use std::str::FromStr;

use pyo3::{prelude::*, types::PyType};

use crate::{warn_deprecated, RecipientError};

#[pyclass(from_py_object, module = "pyrage.tag")]
#[derive(Clone)]
pub(crate) struct Recipient(pub(crate) age::tag::Recipient);

#[pymethods]
impl Recipient {
    #[classmethod]
    fn from_str(cls: &Bound<'_, PyType>, v: &str) -> PyResult<Self> {
        warn_deprecated(
            cls.py(),
            c"pyrage.tag.Recipient is not safe against future cryptographically-relevant quantum computers. Use pyrage.tagpq.Recipient for new tagged recipients; keep existing recipients for compatibility.",
        )?;
        age::tag::Recipient::from_str(v)
            .map(Self)
            .map_err(RecipientError::new_err)
    }

    fn __str__(&self) -> String {
        self.0.to_string()
    }
}

pub(crate) fn module(py: Python<'_>) -> PyResult<Bound<'_, PyModule>> {
    let module = PyModule::new(py, "tag")?;

    module.add_class::<Recipient>()?;

    Ok(module)
}
