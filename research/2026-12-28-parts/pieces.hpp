// The sixth route permits partial cell deletions. A global tag -1 denotes
// a restriction for every history. The input audit excludes coincident
// global tags in the earlier files at the same (row,cell).
map<array<int,4>,Range> pieces;
vector<unsigned char> subdivided;

Range fraction(int id,int z,int side,int tag) {
    auto it=pieces.find({id,z,side,tag});
    if(it==pieces.end())return {z*Q,(z+1)*Q};
    return it->second;
}

// Remove every conditional exclusion compatible with the new hand.
// The coordinate order is that of the child row, prior to any reflection.
void trim(int id,int bin,const Axis& x,const Axis& y,Pieces& remain) {
    int u=int(&x-tree[isrc].data()),v=int(&y-tree[jsrc].data());
    for(auto [z,b,n]:hist.bans[id]){
        auto it=pieces.find({id,z,b,n});
        if(it==pieces.end())continue;
        int h=b^(bin>=0);
        if(hist.before(h?Path{jsrc,v,0}:Path{isrc,u,0},n)==-2)continue;
        erase_part(remain,it->second.lo,it->second.hi);
    }
}
