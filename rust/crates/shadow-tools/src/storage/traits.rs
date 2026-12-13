//! MemoryBackend trait for all storage backends.

use shadow_core::{ShadowError, RetrievalResult};
use serde_json::Value;

pub trait MemoryBackend: Send + Sync {
    fn backend_id(&self) -> &str;
    fn store(
        &self,
        content: &str,
        source: &str,
        metadata: Option<&Value>,
    ) -> Result<String, ShadowError>;
    fn retrieve(
        &self,
        query: &str,
        top_k: usize,
    ) -> Result<Vec<RetrievalResult>, ShadowError>;
    fn delete(&self, doc_id: &str) -> Result<bool, ShadowError>;
    fn clear(&self) -> Result<(), ShadowError>;
    fn count(&self) -> Result<usize, ShadowError>;
}
