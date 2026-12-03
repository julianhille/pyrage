// Classic (non-PQ) types are deprecated in age 0.13 but kept for compatibility.
#![allow(deprecated)]

use std::str::FromStr;

use age::secrecy::ExposeSecret;
use pyo3::{prelude::*, types::PyType};

use crate::{warn_deprecated, IdentityError, RecipientError};

const RECIPIENT_DEPRECATED: &std::ffi::CStr = c"pyrage.x25519.Recipient is not safe against future cryptographically-relevant quantum computers. Use pyrage.pq.Recipient for new recipients; keep existing recipients for compatibility.";

#[pyclass(from_py_object, module = "pyrage.x25519")]
#[derive(Clone)]
pub(crate) struct Recipient(pub(crate) age::x25519::Recipient);

#[pymethods]
impl Recipient {
    #[classmethod]
    fn from_str(cls: &Bound<'_, PyType>, v: &str) -> PyResult<Self> {
        warn_deprecated(cls.py(), RECIPIENT_DEPRECATED)?;
        age::x25519::Recipient::from_str(v)
            .map(Self)
            .map_err(RecipientError::new_err)
    }

    fn __str__(&self) -> String {
        self.0.to_string()
    }
}

#[pyclass(from_py_object, module = "pyrage.x25519")]
#[derive(Clone)]
pub(crate) struct Identity(pub(crate) age::x25519::Identity);

#[pymethods]
impl Identity {
    #[classmethod]
    fn generate(cls: &Bound<'_, PyType>) -> PyResult<Self> {
        warn_deprecated(cls.py(), c"pyrage.x25519.Identity.generate is not safe against future cryptographically-relevant quantum computers. Use pyrage.pq.Identity.generate instead.")?;
        Ok(Self(age::x25519::Identity::generate()))
    }

    #[classmethod]
    fn from_str(_cls: &Bound<'_, PyType>, v: &str) -> PyResult<Self> {
        let identity = age::x25519::Identity::from_str(v)
            .map_err(|e| IdentityError::new_err(e.to_string()))?;

        Ok(Self(identity))
    }

    fn to_public(&self, py: Python<'_>) -> PyResult<Recipient> {
        warn_deprecated(py, RECIPIENT_DEPRECATED)?;
        Ok(Recipient(self.0.to_public()))
    }

    fn __str__(&self) -> String {
        self.0.to_string().expose_secret().into()
    }
}

pub(crate) fn module(py: Python<'_>) -> PyResult<Bound<'_, PyModule>> {
    let module = PyModule::new(py, "x25519")?;

    module.add_class::<Recipient>()?;
    module.add_class::<Identity>()?;

    Ok(module)
}
