from pathlib import Path
s=Path('scope.cpp').read_text()
old='''void require(bool condition, const std::string& message) {
    if (!condition) throw std::runtime_error(message);
}'''
new='''[[gnu::cold,gnu::noinline,noreturn]] void fail(const char* message) {
    throw std::runtime_error(message);
}
inline void require(bool condition,const char* message) {
    if (__builtin_expect(!condition,0)) fail(message);
}'''
assert s.count(old)==1
Path('literal.cpp').write_text(s.replace(old,new))
